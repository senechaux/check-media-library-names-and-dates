"""Adaptador optativo para gphotos-uploader-cli 6.0.0, sin recibos inventados.

El perfil privado adapter.json y los tokens cifrados viven en --state. Nunca se
lee la configuración global del uploader. No autenticar desde el pipeline.
"""

import argparse
from contextlib import contextmanager
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys

from .delivery_client import PROTOCOL
from .filesystem import ConflictError, durable_copy, regular_reader, same_content
from .state import atomic_json

VERSION = "6.0.0"
PROFILE_KEYS = {"target", "account", "client_id", "client_secret", "album", "executable"}


def canonical(path):
    path = Path(path).absolute()
    if path.resolve() != path:
        raise ValueError("Ruta enlazada")
    return path


def private_directory(path):
    path = canonical(path)
    path.mkdir(mode=0o700, parents=True, exist_ok=True)
    info = path.stat()
    if not stat.S_ISDIR(info.st_mode) or info.st_uid != os.getuid() or info.st_mode & 0o077:
        raise ValueError("El estado debe ser privado")
    return path


def read_json(path, *, private=False):
    path = canonical(path)
    with regular_reader(path) as handle:
        info = os.fstat(handle.fileno())
        if private and (info.st_uid != os.getuid() or info.st_mode & 0o077):
            raise ValueError("Perfil no privado")
        raw = handle.read(8 * 1024 * 1024 + 1)
    if len(raw) > 8 * 1024 * 1024:
        raise ValueError("JSON demasiado grande")
    return json.loads(raw)


@contextmanager
def locked(state):
    state = private_directory(state)
    descriptor = os.open(state / "adapter.lock", os.O_CREAT | os.O_RDWR | os.O_NOFOLLOW, 0o600)
    with os.fdopen(descriptor, "r+") as handle:
        fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield state


def profile(state):
    value = read_json(state / "adapter.json", private=True)
    if (not isinstance(value, dict) or set(value) != PROFILE_KEYS
        or any(not isinstance(v, str) or not v.strip() or "\0" in v for v in value.values())
        or not re.fullmatch(r"[A-Za-z0-9_.:-]{1,100}", value["target"])
        or "@" not in value["account"] or len(value["album"]) > 300):
        raise ValueError("Perfil inválido")
    executable = Path(value["executable"])
    if not executable.is_absolute() or not executable.is_file() or not os.access(executable, os.X_OK):
        raise ValueError("Ejecutable absoluto requerido")
    return value


def bind_profile(state, value):
    # El target del pipeline es un alias. Fijar su configuración privada impide
    # cambiar silenciosamente cuenta, aplicación o álbum conservando el alias.
    expected = {"profile_sha256": hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()}
    path = state / "binding.json"
    if path.exists() or path.is_symlink():
        if read_json(path, private=True) != expected:
            raise ValueError("El perfil vinculado al estado cambió")
    else:
        atomic_json(path, expected)


def invoke(executable, config, args, *, interactive=False):
    # Heredar el grupo del wrapper permite que el timeout del pipeline termine
    # también al uploader. No usar aquí run_tool(start_new_session=True).
    command = [executable, "--config", str(config), *args]
    child = subprocess.Popen(command, stdin=None if interactive else subprocess.DEVNULL,
                             stdout=None if interactive else subprocess.PIPE,
                             stderr=None if interactive else subprocess.PIPE)
    try:
        stdout, stderr = child.communicate(timeout=None if interactive else 600)
    except BaseException:
        child.kill()
        child.communicate()
        raise
    if child.returncode:
        raise ValueError("El uploader ha fallado; no repetir una entrega incierta")
    # Cobra imprime version en stderr en el binario real v6. No mezclar ni
    # devolver stderr de autenticación/carga: puede contener datos privados.
    output = (stdout or b"") + (stderr or b"") if args == ["version"] else (stdout or b"")
    return output.decode("utf-8", errors="replace")


def configure(state, value, folder):
    config = private_directory(state / "uploader")
    # Solo JSON generado: nunca copiar Jobs ni rutas de una configuración ajena.
    atomic_json(config / "config.hjson", {
        "APIAppCredentials": {"ClientID": value["client_id"], "ClientSecret": value["client_secret"]},
        "Account": value["account"], "SecretsBackendType": "file",
        "Jobs": [{"SourceFolder": str(folder), "Album": "name:" + value["album"],
                  # Vacío significa solo imágenes en v6. La carpeta ya contiene
                  # exclusivamente las copias acreditadas del manifiesto.
                  "DeleteAfterUpload": False, "IncludePatterns": ["_ALL_FILES_"], "ExcludePatterns": []}],
    })
    return config


def prepare_scope(state, scope_path):
    scope_path = canonical(scope_path)
    scope = read_json(scope_path)
    if (not isinstance(scope, dict) or scope.get("protocol") != PROTOCOL
        or not re.fullmatch(r"[A-Za-z0-9_-]{1,100}", scope.get("job_id", ""))
        or not isinstance(scope.get("files"), list) or not scope["files"]):
        raise ValueError("Alcance inválido")
    folder = private_directory(state / "jobs" / scope["job_id"] / "files")
    expected = {}
    root = scope_path.parent / "files"
    for item in scope["files"]:
        file_id = item["file_id"]
        if not isinstance(file_id, str) or not re.fullmatch(r"[A-Za-z0-9_-]{1,100}", file_id):
            raise ValueError("ID inválido")
        source = canonical(item["path"])
        if not source.is_relative_to(root) or source == root:
            raise ValueError("Archivo fuera del alcance privado")
        suffix = source.suffix.lower()
        if suffix not in (".jpg", ".jpeg", ".mp4"):
            raise ValueError("Formato de entrega no admitido")
        sha = item["sha256"]
        if not isinstance(sha, str) or not re.fullmatch(r"[0-9a-f]{64}", sha):
            raise ValueError("Huella inválida")
        destination = folder / (file_id + suffix)
        if file_id in expected:
            raise ValueError("Identidad repetida")
        expected[file_id] = (source, destination, sha)
    # Cualquier archivo ajeno (incluido oculto, subdirectorio o enlace) impide push.
    destinations = {entry[1] for entry in expected.values()}
    if set(folder.iterdir()) - destinations:
        raise ValueError("La carpeta de envío contiene elementos ajenos")
    for source, destination, sha in expected.values():
        if not same_content(source, sha):
            raise ValueError("Copia aprobada modificada")
        if destination.exists() or destination.is_symlink():
            canonical(destination)
            if not same_content(destination, sha):
                raise ValueError("Copia de envío modificada")
        else:
            durable_copy(source, destination, sha)
    if set(folder.iterdir()) != destinations or any(not same_content(p, sha) for _, p, sha in expected.values()):
        raise ValueError("Carpeta de envío no acreditada")
    return folder


def execute(command, state, *, scope=None, target=None):
    with locked(state) as state:
        value = profile(state)
        if target is not None and value["target"] != target:
            raise ValueError("Destino distinto del perfil")
        bind_profile(state, value)
        empty = private_directory(state / "empty")
        if any(empty.iterdir()):
            raise ValueError("La carpeta de autenticación debe estar vacía")
        folder = prepare_scope(state, scope) if scope is not None else empty
        config = configure(state, value, folder)
        version = invoke(value["executable"], config, ["version"])
        if version.strip() != "gphotos-uploader-cli Version: " + VERSION:
            raise ValueError("Versión de uploader no evaluada")
        if command == "prepare":
            return {"prepared": True, "uploader_version": VERSION}
        if command == "auth":
            invoke(value["executable"], config, ["auth"], interactive=True)
            return {"authentication_completed": True}
        # El backend file evita sobrescribir tokens globales del llavero.
        # La clave se hereda del entorno, nunca de argumentos/TOML/informes.
        if not os.environ.get("GPHOTOS_CLI_TOKENSTORE_KEY"):
            raise ValueError("Falta clave externa para el almacén cifrado")
        if command == "--auth-check":
            invoke(value["executable"], config, ["list", "albums", "--no-headers", "--no-progress"])
            return {"authenticated": True, "scope_limited": True, "target": value["target"]}
        if command == "submit":
            if scope is None:
                raise ValueError("Submit exige alcance")
            invoke(value["executable"], config, ["push"])
            # v6 descarta IDs y puede continuar tras errores. Cero NO son recibos.
            return {"command_succeeded": True, "individual_receipts": False}
        raise ValueError("Comando inválido")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("prepare", "auth", "submit", "--auth-check", "--capabilities"), nargs="?")
    parser.add_argument("--capabilities", action="store_true", dest="capabilities")
    parser.add_argument("--auth-check", action="store_true", dest="auth_check")
    parser.add_argument("--state")
    parser.add_argument("--scope")
    parser.add_argument("--target")
    args = parser.parse_args(argv)
    command = "--capabilities" if args.capabilities else "--auth-check" if args.auth_check else args.command
    if command == "--capabilities":
        print(json.dumps({"protocol": PROTOCOL, "scope": "manifest-only", "version": "1.0.0", "simulated": False}))
        return 0
    if not args.state or command is None or (command in ("submit", "--auth-check") and (not args.scope or not args.target)):
        parser.error("Se requieren --state y, para preflight/submit, --scope y --target")
    try:
        result = execute(command, args.state, scope=args.scope, target=args.target)
    except (OSError, ValueError, KeyError, TypeError, ConflictError, subprocess.SubprocessError):
        print("Adaptador gphotos detenido: revisar perfil privado, alcance, versión, autenticación o resultado incierto; no se muestran datos del cliente.", file=sys.stderr)
        return 1
    print(json.dumps(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

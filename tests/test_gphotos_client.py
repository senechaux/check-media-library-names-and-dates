"""Ejecutable de uploader SIMULADO. No red, cuentas ni secretos reales."""

import hashlib
import json
import os
from pathlib import Path
import sys

import pytest

from media_library import gphotos_client as client
from media_library.delivery_client import DeliveryClient, DeliveryClientError, PROTOCOL


@pytest.fixture
def case(tmp_path, monkeypatch):
    state = tmp_path / "private-state"
    state.mkdir(mode=0o700)
    executable = tmp_path / "uploader-stub"
    executable.write_text("#!" + sys.executable + '''
import json,sys,os
from pathlib import Path
config=Path(sys.argv[2]); command=sys.argv[3:]
if command==['version']:
    print('gphotos-uploader-cli Version: '+os.environ.get('STUB_VERSION','6.0.0'),file=sys.stderr);sys.exit()
value=json.loads((config/'config.hjson').read_text())
assert value['SecretsBackendType']=='file'
assert len(value['Jobs'])==1
job=value['Jobs'][0]
assert job['DeleteAfterUpload'] is False
assert job['ExcludePatterns']==[]
assert Path(job['SourceFolder']).is_relative_to(config.parent)
if command[0]=='list':
    print('SYNTHETIC_SECRET_MUST_NOT_BE_LOGGED')
    sys.exit(int(os.environ.get('STUB_AUTH_CODE','0')))
assert command==['push']
__import__('time').sleep(float(os.environ.get('STUB_PUSH_DELAY','0')))
def included(path):
    # Semántica pública de filter.Compile v6: vacío selecciona solo imágenes.
    patterns=job['IncludePatterns'] or ['_IMAGE_EXTENSIONS_']
    return ('_ALL_FILES_' in patterns
            or ('_IMAGE_EXTENSIONS_' in patterns and path.suffix=='.jpg')
            or ('_ALL_VIDEO_FILES_' in patterns and path.suffix=='.mp4'))
payload={p.name:__import__('hashlib').sha256(p.read_bytes()).hexdigest()
         for p in Path(job['SourceFolder']).iterdir() if included(p)}
counter=config.parent/'submits.json'
previous=json.loads(counter.read_text()) if counter.exists() else []
counter.write_text(json.dumps(previous+[payload]))
print('SYNTHETIC_SECRET_MUST_NOT_BE_LOGGED',file=sys.stderr)
sys.exit(int(os.environ.get('STUB_PUSH_CODE','0')))
''')
    executable.chmod(0o700)
    profile = {"target": "synthetic-test", "account": "fixture@example.invalid",
               "client_id": "synthetic-id", "client_secret": "SYNTHETIC_SECRET_MUST_NOT_BE_LOGGED",
               "album": "Synthetic trial", "executable": str(executable)}
    path = state / "adapter.json"
    path.write_text(json.dumps(profile))
    path.chmod(0o600)
    root = tmp_path / "audited-job"
    (root / "files" / "nested").mkdir(parents=True)
    paths = [root / "files" / "nested" / "same.jpg", root / "files" / "same.mp4"]
    for i, p in enumerate(paths):
        p.write_bytes(b"synthetic-payload-" + str(i).encode())
    files = [{"file_id": str(i), "path": str(p), "sha256": hashlib.sha256(p.read_bytes()).hexdigest()}
             for i, p in enumerate(paths)]
    scope = {"protocol": PROTOCOL, "job_id": "job-1", "files": files}
    scope_path = root / "scope.json"
    scope_path.write_text(json.dumps(scope))
    monkeypatch.setenv("GPHOTOS_CLI_TOKENSTORE_KEY", "synthetic-key-not-a-real-password")
    return state, scope_path, scope


def settings(state):
    shared = ["-m", "media_library.gphotos_client"]
    inputs = ["--state", "{state}", "--scope", "{scope}", "--target", "synthetic-test"]
    return {"executable": sys.executable, "capability_args": shared + ["--capabilities"],
            "auth_args": shared + ["--auth-check"] + inputs,
            "args": shared + ["submit"] + inputs, "target": "synthetic-test"}


def test_real_wrapper_protocol_copies_exact_scope_without_receipts_or_secret_output(case, capsys):
    from media_library.delivery_settings import parse_delivery_settings
    state, scope_path, scope = case
    cfg = parse_delivery_settings({**settings(state), "mode": "configured-cli", "allow_cli": True}, state.parent)
    transport = DeliveryClient(cfg)
    values = {"scope": str(scope_path), "state": str(state)}
    assert transport.preflight(values)["scope"] == "manifest-only"
    result = transport.submit(values)
    assert result["command_succeeded"]
    payloads = json.loads((state / "submits.json").read_text())
    expected = {i["file_id"] + Path(i["path"]).suffix: i["sha256"] for i in scope["files"]}
    assert payloads == [expected]
    assert not (scope_path.parent / "receipts.json").exists()
    assert "SYNTHETIC_SECRET" not in str(result) + str(capsys.readouterr())
    assert all(Path(i["path"]).exists() for i in scope["files"])


def test_video_only_scope_does_not_send_photo_from_same_input_folder(case):
    state, scope_path, scope = case
    scope["files"] = [i for i in scope["files"] if i["path"].endswith(".mp4")]
    scope_path.write_text(json.dumps(scope))
    result = DeliveryClient(settings(state)).submit({"scope": str(scope_path), "state": str(state)})
    assert result["command_succeeded"]
    assert json.loads((state / "submits.json").read_text()) == [{"1.mp4": scope["files"][0]["sha256"]}]


@pytest.mark.parametrize("fault", ["outside", "symlink", "hash", "duplicate", "extra", "nested", "destination-link", "destination-changed"])
def test_bad_scope_never_reaches_uploader(case, tmp_path, fault):
    state, scope_path, scope = case
    if fault == "outside":
        other = tmp_path / "outside.jpg"
        other.write_bytes(Path(scope["files"][0]["path"]).read_bytes())
        scope["files"][0]["path"] = str(other)
    elif fault == "symlink":
        path = Path(scope["files"][0]["path"])
        target = tmp_path / "target.jpg"
        target.write_bytes(path.read_bytes()); path.unlink(); path.symlink_to(target)
    elif fault == "hash":
        Path(scope["files"][0]["path"]).write_bytes(b"changed")
    elif fault == "duplicate":
        scope["files"].append(scope["files"][0])
    else:
        folder = client.prepare_scope(state, scope_path)
        if fault == "extra":
            (folder / ".hidden.jpg").write_bytes(b"not approved")
        elif fault == "nested":
            (folder / "extra-directory").mkdir()
        elif fault == "destination-link":
            (folder / "0.jpg").unlink(); (folder / "0.jpg").symlink_to(scope["files"][0]["path"])
        else:
            (folder / "0.jpg").write_bytes(b"changed")
    scope_path.write_text(json.dumps(scope))
    assert client.main(["submit", "--state", str(state), "--scope", str(scope_path), "--target", "synthetic-test"]) == 1
    assert not (state / "submits.json").exists()


@pytest.mark.parametrize("fault", ["version", "target", "auth", "password", "profile-permissions", "state-permissions"])
def test_preflight_refuses_invalid_authentication_or_profile(case, monkeypatch, fault):
    state, scope_path, _ = case
    cfg = settings(state)
    if fault == "version": monkeypatch.setenv("STUB_VERSION", "7.0.0")
    elif fault == "target": cfg["auth_args"][-1] = "another-target"
    elif fault == "auth": monkeypatch.setenv("STUB_AUTH_CODE", "3")
    elif fault == "password": monkeypatch.delenv("GPHOTOS_CLI_TOKENSTORE_KEY")
    elif fault == "profile-permissions": (state / "adapter.json").chmod(0o644)
    else: state.chmod(0o755)
    with pytest.raises(DeliveryClientError):
        DeliveryClient(cfg).preflight({"scope": str(scope_path), "state": str(state)})
    assert not (state / "submits.json").exists()


def test_failed_push_reports_failure_without_receipt_or_sensitive_diagnostic(case, monkeypatch, capsys):
    state, scope_path, _ = case
    monkeypatch.setenv("STUB_PUSH_CODE", "7")
    assert client.main(["submit", "--state", str(state), "--scope", str(scope_path), "--target", "synthetic-test"]) == 1
    assert len(json.loads((state / "submits.json").read_text())) == 1
    assert "SYNTHETIC_SECRET" not in str(capsys.readouterr())


def test_prepare_uses_empty_folder_and_isolated_encrypted_backend(case):
    state, _, _ = case
    result = client.execute("prepare", state)
    assert result["prepared"]
    config = json.loads((state / "uploader" / "config.hjson").read_text())
    assert config["SecretsBackendType"] == "file"
    assert config["Jobs"][0]["SourceFolder"] == str(state / "empty")
    assert not any((state / "empty").iterdir())
    assert (state / "uploader" / "config.hjson").stat().st_mode & 0o077 == 0
    assert not (state / "submits.json").exists()


def test_parallel_use_of_same_uploader_state_is_rejected(case):
    state, scope_path, _ = case
    with client.locked(state):
        result = DeliveryClient(settings(state)).submit({"scope": str(scope_path), "state": str(state)})
    assert result["command_succeeded"] is False
    assert not (state / "submits.json").exists()


@pytest.mark.parametrize("field", ["account", "client_id", "client_secret", "album"])
def test_same_alias_cannot_silently_change_bound_private_profile(case, field):
    state, scope_path, _ = case
    client.execute("prepare", state)
    path = state / "adapter.json"
    data = json.loads(path.read_text()); data[field] += "-changed"
    path.write_text(json.dumps(data))
    assert client.main(["submit", "--state", str(state), "--scope", str(scope_path), "--target", "synthetic-test"]) == 1
    assert not (state / "submits.json").exists()


def test_parent_timeout_stops_uploader_before_late_submit(case, monkeypatch):
    import time
    state, scope_path, _ = case
    monkeypatch.setenv("STUB_PUSH_DELAY", "2")
    result = DeliveryClient(settings(state), timeout=0.5).submit({"scope": str(scope_path), "state": str(state)})
    assert result["timed_out"] and not result["command_succeeded"]
    time.sleep(2.1)
    assert not (state / "submits.json").exists()


@pytest.mark.integration
def test_installed_gphotos_prepares_without_authentication_or_upload(case):
    import shutil
    executable = shutil.which("gphotos-uploader-cli")
    if not executable:
        pytest.skip("Falta gphotos-uploader-cli 6.0.0 real")
    state, _, _ = case
    path = state / "adapter.json"
    data = json.loads(path.read_text()); data["executable"] = executable
    path.write_text(json.dumps(data))
    assert client.execute("prepare", state)["prepared"]
    assert not (state / "uploader" / "tokens").exists()
    assert not (state / "uploader" / "uploaded_files").exists()
    assert not (state / "submits.json").exists()


@pytest.mark.integration
@pytest.mark.parametrize("push_code", [0, 7])
def test_pipeline_wrapper_pauses_and_resumes_without_repeating_submit(case, config_file, monkeypatch, push_code):
    # Exportación/ExifTool reales; el único transporte es el ejecutable simulado.
    from export_support import configure_export, make_jpeg, make_video, run_real
    from media_library.exiftool import ExifTool
    from pipeline_support import ScriptConsole
    import shutil

    executable = os.environ.get("MEDIA_LIBRARY_EXIFTOOL") or shutil.which("exiftool")
    if not executable or not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        pytest.skip("Faltan ExifTool/FFmpeg/ffprobe reales")
    state, _, _ = case
    config = configure_export(config_file, ExifTool(executable), metadata=True)
    make_jpeg(config.source / "2026-01-02 04.04.05.JPG", exif=True)
    make_video(config.source / "2026-01-02 04.04.06.mp4", codec="libx264", audio=True)
    options = {**settings(state), "mode": "configured-cli", "allow_cli": True,
               "state_dir": str(state), "backup_dir": str(state.parent / "backup"),
               "require_capture_date": True}
    raw = config_file.read_text().replace('delivery="disabled"', 'delivery="auto"')
    raw += "\n[delivery]\n" + "\n".join(f"{k}={json.dumps(v)}" for k, v in options.items()) + "\n"
    config_file.write_text(raw)
    monkeypatch.setenv("STUB_PUSH_CODE", str(push_code))
    code, report = run_real(config_file, "--apply")
    assert code == 2, report
    assert report["delivery"]["state"] == ("COMMAND_SUCCEEDED" if push_code == 0 else "UNCERTAIN")
    counter = state / "submits.json"
    assert len(json.loads(counter.read_text())) == 1
    payload = json.loads(counter.read_text())[0]
    assert {Path(name).suffix for name in payload} == {".jpg", ".mp4"}
    assert set(payload.values()) == {item["sha256"] for item in report["coverage"]["exported"]}
    code, again = run_real(config_file, "--resume", report["run_id"])
    assert code == 2 and len(json.loads(counter.read_text())) == 1
    decision = "delivery_confirmed=true" if push_code == 0 else "delivery_resolution=delivered"
    code, completed = run_real(config_file, "--resume", again["run_id"],
                               console=ScriptConsole(["decidir " + decision, "comprobar"]))
    assert code == 0, completed
    assert completed["delivery"]["backup"]["verified"]
    assert completed["delivery"]["remote_presence_verified"] is False
    assert len(json.loads(counter.read_text())) == 1
    assert "SYNTHETIC_SECRET_MUST_NOT_BE_LOGGED" not in json.dumps(completed)
    code, final = run_real(config_file, "--resume", completed["run_id"])
    assert code == 0 and len(json.loads(counter.read_text())) == 1

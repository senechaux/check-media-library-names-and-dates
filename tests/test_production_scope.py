"""El alcance 20xx debe podar carpetas ajenas antes de leer sus medios."""

import fnmatch
import json
from pathlib import Path
import re

from media_library.config import load_config
from media_library import inventory as scanner


def test_production_scope_prunes_non_year_roots_and_keeps_future_year_and_nested_albums(tmp_path, monkeypatch):
    template = Path(__file__).resolve().parents[1] / "media-library.production.example.toml"
    source = tmp_path / "source"
    selected = {
        "2000/photo.jpg", "2026/photo.jpg", "2027/photo.jpg", "2099/photo.jpg",
        "2026/album/subfolder/photo.jpg", "2026/Camera Uploads/photo.jpg",
        "2026/2027 pendiente/photo.jpg",
    }
    excluded = {
        "Camera Uploads/trap.jpg", "1999/trap.jpg", "2100/trap.jpg", "1/trap.jpg",
        "2/trap.jpg", "20/trap.jpg", "202/trap.jpg", "20x6/trap.jpg", "202x/trap.jpg",
        "20260/trap.jpg", "2026 pendiente/trap.jpg", "20x/trap.jpg", "210/trap.jpg",
        "2026-note.jpg", "notes.jpg", "2026/.DS_Store", "2026/album/.localized",
    }
    for relative in selected | excluded:
        path = source / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(b"\xff\xd8\xffsynthetic inventory header")
    paths = {name: str(tmp_path / name) for name in ("workspace", "archive", "export")}
    paths["source"] = str(source)
    block = "[paths]\n" + "\n".join(f"{name} = {json.dumps(value)}" for name, value in paths.items()) + "\n\n"
    text, count = re.subn(r"(?ms)^\[paths\]\n.*?(?=^\[)", block, template.read_text(), count=1)
    assert count == 1
    config_path = tmp_path / "config.toml"
    config_path.write_text(text)
    config = load_config(config_path)
    opened = []
    reader = scanner.regular_reader

    def observe(path):
        opened.append(Path(path).relative_to(source).as_posix())
        return reader(path)

    def no_probe(*args, **kwargs):
        raise AssertionError("El inventario no debe sondear archivos de las carpetas excluidas")

    monkeypatch.setattr(scanner, "regular_reader", observe)
    entries, result = scanner.inventory(config, runner=no_probe)
    assert result.state == "COMPLETED", result.issues
    assert set(opened) == selected
    assert {e.relative_path for e in entries} == selected
    assert all(any(fnmatch.fnmatchcase(e.relative_path, p) for p in config.pipeline["include"]) for e in entries)
    assert all(not any(fnmatch.fnmatchcase(p, pattern) for pattern in config.pipeline["include"])
               for p in ("Camera Uploads/trap.jpg", "20260/trap.jpg", "2026 pendiente/trap.jpg", "notes.jpg"))

"""Build the installable starter mod and the two-mod source workshop."""
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

examples = Path(__file__).resolve().parents[1] / "docs" / "examples"


def package(folder, root):
    with ZipFile(examples / f"{root}.zip", "w") as archive:
        for source in sorted(folder.rglob("*")):
            relative = source.relative_to(folder)
            if not source.is_file() or any(part.startswith(".") for part in relative.parts):
                continue
            if source.suffix in {".iml", ".zip"} or source.name == "mod-list.json":
                continue
            entry = ZipInfo(f"{root}/{relative.as_posix()}", date_time=(2026, 1, 1, 0, 0, 0))
            entry.compress_type = ZIP_DEFLATED
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, source.read_bytes())


starter = examples / "starter" / "fde-hand-crank"
info = json.loads((starter / "info.json").read_text(encoding="utf-8"))
package(starter, f"{info['name']}_{info['version']}")
package(examples / "workshop", "workshop")

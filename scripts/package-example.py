"""Build the downloadable workshop from the two example source mods."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

examples = Path(__file__).resolve().parents[1] / "docs" / "examples"
with ZipFile(examples / "workshop.zip", "w") as archive:
    for source in sorted((examples / "workshop").rglob("*")):
        if source.is_file() and not any(part.startswith(".") for part in source.relative_to(examples).parts):
            entry = ZipInfo(source.relative_to(examples).as_posix(), date_time=(2026, 1, 1, 0, 0, 0))
            entry.compress_type = ZIP_DEFLATED
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, source.read_bytes())

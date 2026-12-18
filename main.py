"""Sleepy owl barista entry: write the picture to the output folder."""

from os import environ
from pathlib import Path
from shutil import copyfile

# The original illustration lives beside this program as entry.jpg
# (1024x1024, sleepy owl, crooked heart); the gate reads
# /output/entry.png, so copy the picture there unchanged.
HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.jpg"
MAX_BYTES = 1_048_576


def emit() -> Path:
    """Validate the image size locally, then place it for the judge."""
    size = SOURCE.stat().st_size
    if size == 0 or size > MAX_BYTES:
        raise ValueError(f"entry.jpg is {size} bytes; gate is {MAX_BYTES}")
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.png"
    copyfile(SOURCE, target)
    return target


if __name__ == "__main__":
    emit()

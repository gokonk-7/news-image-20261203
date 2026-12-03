# main.py — make.fun news-image-20261203 entry (Python 3.13, stdlib only).
#
# The entry is the finished front-page image entry.png beside this file
# (drawn by render.py in this same repository). This program copies it to
# /output/entry.png, or to $MAKEFUN_OUTPUT_DIR when that is set.
#
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
#
# The copy is byte-for-byte, so two runs write identical output. The gate
# limits are checked here as a local warning on stderr; the gate itself
# re-checks the whole file.

import os
import shutil
import struct
import sys
from pathlib import Path

MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
DEST_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
DEST = DEST_DIR / "entry.png"


def png_size(path: Path) -> tuple[int, int] | None:
    """Width and height from a PNG's IHDR chunk, or None if not a PNG."""
    with path.open("rb") as f:
        head = f.read(33)
    if len(head) < 29 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def check_limits(path: Path) -> list[str]:
    """Each gate limit the picture is past, as a warning line; empty if fine."""
    size = path.stat().st_size
    problems = []
    if size > MAX_BYTES:
        problems.append(f"picture cap: entry.png is {size:,} bytes "
                        f"(max {MAX_BYTES:,})")
    dims = png_size(path)
    if dims is None:
        problems.append("picture: entry.png is not a PNG whose size can be read")
    elif dims[0] > MAX_WIDTH or dims[1] > MAX_HEIGHT:
        problems.append(f"picture cap: entry.png is {dims[0]}x{dims[1]} pixels "
                        f"(max {MAX_WIDTH}x{MAX_HEIGHT})")
    return problems


def main() -> None:
    DEST_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    for line in check_limits(DEST):
        print(f"main.py: {line}", file=sys.stderr)


if __name__ == "__main__":
    main()

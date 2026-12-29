"""Entry for make.fun bounty: One Image: The Cat Who Definitely Didn't Touch the Sofa.

Writes exactly one image to /output/entry.png, where the grader looks
for it ($MAKEFUN_OUTPUT_DIR overrides the directory for local runs).
"""

import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "cat.png"
MAX_BYTES = 1024 * 1024  # 1 MiB gate
EXPECTED_SIZE = (1024, 1024)


def png_size(path: Path) -> tuple[int, int]:
    with path.open("rb") as fh:
        header = fh.read(24)
    if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"{path} is not a PNG file")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main() -> int:
    if not SOURCE.is_file():
        print(f"missing source image: {SOURCE}", file=sys.stderr)
        return 1

    size = png_size(SOURCE)
    if size != EXPECTED_SIZE:
        print(f"expected {EXPECTED_SIZE}, got {size}", file=sys.stderr)
        return 1

    byte_count = SOURCE.stat().st_size
    if byte_count > MAX_BYTES:
        print(f"image is {byte_count} bytes, over the 1 MiB gate", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")).expanduser()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(SOURCE, target)
    print(f"wrote {target} ({size[0]}x{size[1]}, {byte_count} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

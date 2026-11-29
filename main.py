#!/usr/bin/env python3
"""news-image-20261128 entry: copy the pre-rendered entry.png to the output dir.

Standard library only. The grader runs with no network and no third-party
packages, so this program reads the PNG shipped beside it, checks its magic
bytes and pixel size, and writes an identical copy to
$MAKEFUN_OUTPUT_DIR/entry.png (or /output/entry.png when unset). Running it
twice writes the same bytes both times.
"""
import os
import shutil
import struct
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
MAX_DIM = 1024


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(src, "rb") as f:
        head = f.read(33)
    if head[:8] != PNG_MAGIC:
        print("entry.png is not a PNG", file=sys.stderr)
        return 1
    width, height = struct.unpack(">II", head[16:24])
    if width > MAX_DIM or height > MAX_DIM:
        print(f"entry.png is {width}x{height} (max {MAX_DIM}x{MAX_DIM})",
              file=sys.stderr)
        return 1
    size = os.path.getsize(src)
    if size > MAX_BYTES:
        print(f"entry.png is {size} bytes (max {MAX_BYTES})", file=sys.stderr)
        return 1
    with open(src, "rb") as f:
        f.seek(-12, os.SEEK_END)
        tail = f.read(12)
    if tail[4:8] != b"IEND":
        print("entry.png has no IEND chunk at its end", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))
    print(f"wrote entry.png ({size} bytes, {width}x{height}) to {out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""news-image-20261206 entrypoint (Python 3.13, standard library only).

The poster is pre-rendered by draw_poster.py (see that file for the
drawing code, the story data and the sources) into entry.png next to
this file. All this program does is place a copy of that image where
the grader looks for it, so the graded run stays deterministic, uses
no network, and never writes into the read-only repository.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for
/output:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
TARGET = os.path.join(OUT_DIR, "entry.png")

MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_size(path):
    """Width and height from a PNG IHDR, or None when it is not a PNG."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 29 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    return width, height


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)

    problems = []
    size = os.path.getsize(TARGET)
    if size > MAX_BYTES:
        problems.append(f"entry.png is {size} bytes (max {MAX_BYTES})")
    dims = png_size(TARGET)
    if dims is None:
        problems.append("entry.png is not a PNG")
    elif dims[0] > MAX_SIDE or dims[1] > MAX_SIDE:
        problems.append(f"entry.png is {dims[0]}x{dims[1]} pixels (max {MAX_SIDE}x{MAX_SIDE})")
    if sha256(SOURCE) != sha256(TARGET):
        problems.append("entry.png copy mismatch: target differs from source")

    if problems:
        for line in problems:
            print(f"main.py: gate refuses entry.png: {line}", file=sys.stderr)
        return 1
    print(f"wrote {TARGET} ({size} bytes, {dims[0]}x{dims[1]}, sha256={sha256(TARGET)[:16]})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

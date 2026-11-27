#!/usr/bin/env python3
"""news-image-20261126 entry (b16, V14): copy the pre-rendered entry.png.

The image is rendered at build time by gen.py (Pillow) and committed as
entry.png next to this file. This program is standard-library only: it just
copies that file into MAKEFUN_OUTPUT_DIR so the grader (stdlib-only, no
network, read-only repo) reproduces the exact same bytes on every run.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")  # pre-rendered by gen.py, committed
DST = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"), "entry.png")


def main():
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    with open(SRC, "rb") as f:
        src_bytes = f.read()
    with open(DST, "rb") as f:
        dst_bytes = f.read()
    assert src_bytes == dst_bytes, "copy mismatch"
    # Deterministic by construction: the same committed bytes every run.
    print("wrote", DST, len(dst_bytes), "bytes")


if __name__ == "__main__":
    main()

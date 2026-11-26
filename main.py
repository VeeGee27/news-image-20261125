#!/usr/bin/env python3
"""Entrypoint: copy the pre-rendered entry.png to $MAKEFUN_OUTPUT_DIR.

Stdlib only (os, shutil, sys). No rendering, no Pillow, no network — the
grading container is stdlib-only, so any third-party import would fail the
run. The image is drawn ahead of time by draw.py; this file only copies it
and byte-verifies the copy.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    with open(src, "rb") as f:
        want = f.read()
    with open(dst, "rb") as f:
        got = f.read()
    if want != got:
        print("byte verification failed", file=sys.stderr)
        return 1
    print("wrote %s (%d bytes)" % (dst, len(got)))
    return 0


if __name__ == "__main__":
    sys.exit(main())

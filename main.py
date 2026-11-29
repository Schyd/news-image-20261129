#!/usr/bin/env python3
"""Sunday 29 November 2026 in one picture.

Copies the pre-rendered front page (entry.png, 1024x1024) to the output
directory as entry.png.

The image was rendered once by the builder from the 35 stories of
Sunday 29 November 2026 (4 lead + 8 pictured + 23 brief, 9 regions,
every story dated 29 Nov, each marked CONFIRMED / REPORTED / FORECAST)
and is shipped in this repository as entry.png, next to this program.

Standard library only: no third-party packages are used, so this runs
in a bare Python image (nothing is installed before it runs).
Deterministic: a plain byte-for-byte copy, no randomness, no clock,
no network. The output directory is created if needed and is never
deleted or emptied.
"""
import os
import shutil
import sys

INPUT_NAME = "entry.png"
OUTPUT_NAME = "entry.png"


def _input_dir():
    env = os.environ.get("MAKEFUN_INPUT_DIR")
    if env:
        return env
    return os.path.dirname(os.path.abspath(__file__))


def _output_dir():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    return "/output"


def main():
    src = os.path.join(_input_dir(), INPUT_NAME)
    out_dir = _output_dir()
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, OUTPUT_NAME)
    if not os.path.isfile(src):
        print("missing input image: %s" % src, file=sys.stderr)
        return 1
    if os.path.abspath(src) == os.path.abspath(dst):
        size = os.path.getsize(dst)
        print("entry image already at %s (%d bytes)" % (dst, size))
        return 0
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    print("wrote %s (%d bytes)" % (dst, size))
    return 0


if __name__ == "__main__":
    sys.exit(main())

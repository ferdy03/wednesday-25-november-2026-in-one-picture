#!/usr/bin/env python3
"""Entry program for make.fun: 'Sum up 25 November's world news in one image'.

The picture itself is already in this repository as news_image.png: a
front-page collage of twelve stories from Wednesday 25 November 2026,
drawn by make_news_image.py. This program only moves that finished
picture to the place the grader expects it, /output/entry.png.

It uses nothing but the standard library, reads no network and writes
the same bytes every run, because the picture file never changes here.
When MAKEFUN_OUTPUT_DIR is set (for a local test run), that directory
is used instead of /output.
"""

import os
import shutil
from pathlib import Path

REPO = Path(__file__).resolve().parent
PICTURE = REPO / "news_image.png"
TARGET = "entry.png"


def destination() -> Path:
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        Path(wanted).mkdir(parents=True, exist_ok=True)
    except OSError:
        wanted = str(REPO / "out")
        Path(wanted).mkdir(parents=True, exist_ok=True)
    return Path(wanted) / TARGET


def run() -> None:
    out = destination()
    shutil.copyfile(PICTURE, out)
    # Sanity check: the grader only accepts a whole PNG, so make sure
    # the copy really starts with the PNG signature before we report it.
    with open(out, "rb") as handle:
        magic = handle.read(8)
    assert magic == b"\x89PNG\r\n\x1a\n", "copied file is not a PNG"
    print(f"wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    run()

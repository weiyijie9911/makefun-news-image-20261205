#!/usr/bin/env python3
"""make.fun bounty: Sum up 5 December's world news in one image.

Writes one image to /output/entry.png.

The image (assets/entry.png) was rendered locally by generate.py from
news verified against public reporting on 2026-12-05 (AP, Reuters, WSJ,
CNN, SCMP, The Straits Times, The Manila Times). This program simply
copies the finished image into place -- the brief explicitly allows
"the simplest program copies an image the repository holds".

Why copy instead of render at run time: the sandbox run must be
byte-identical on both runs and needs no network and no system fonts.
Copying is deterministic by construction.

Usage:
    python3 main.py            # writes /output/entry.png
    OUTPUT_PATH=out.png python3 main.py   # override (local testing only)
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "assets", "entry.png")
DST = os.environ.get("OUTPUT_PATH", "/output/entry.png")


def main() -> int:
    if not os.path.isfile(SRC):
        print(f"missing bundled image: {SRC}", file=sys.stderr)
        return 1
    parent = os.path.dirname(DST)
    if parent:
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(SRC, DST)
    print(f"wrote {DST} ({os.path.getsize(DST)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

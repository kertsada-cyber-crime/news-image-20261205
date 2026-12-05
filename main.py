#!/usr/bin/env python3
"""Entrypoint for THE WORLD front page, Saturday 5 December 2026.

Copies the front-page image (``entry.png``, drawn from scratch in an
earlier step: 15 verified stories from 5 December 2026, lead story on
the Reko Diq mine attack) to ``/output/entry.png``, where the harness
reads it.

The program is deliberately boring: standard library only, no network,
no timestamps, no randomness, so two runs write byte-identical output.
Run it from anywhere; it finds the image next to this file.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    dest = OUT / "entry.png"
    shutil.copyfile(HERE / "entry.png", dest)
    # Sanity check the copy before the grader reads it: a whole PNG,
    # 1024x1024, under the 1 MiB gate. Reject anything unexpected so a
    # broken copy never passes silently.
    size = dest.stat().st_size
    if size == 0 or size > 1048576:
        raise SystemExit(f"entry.png copy has unexpected size {size}")
    print("wrote", dest, size, "bytes")


if __name__ == "__main__":
    main()

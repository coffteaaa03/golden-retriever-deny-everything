#!/usr/bin/env python3
"""Deny Everything: The Golden Retriever Sofa Cushion Contest (make.fun entry).

Writes one editorial cartoon to /output/entry.png: a golden retriever
sitting proudly in exploded sofa cushion fluff, denying everything.
The image asset (entry.png, 1024x1024 PNG) ships in this repo and is
copied byte-for-byte. Self-contained: no network, no secrets.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, "entry.png")


def main() -> None:
    if not os.path.isfile(ASSET):
        raise SystemExit(f"missing entry image asset: {ASSET}")
    size = os.path.getsize(ASSET)
    assert 0 < size <= 1024 * 1024, "entry image must be at most 1 MiB"
    with open(ASSET, "rb") as f:
        header = f.read(24)
    assert header[:8] == b"\x89PNG\r\n\x1a\n", "entry image must be a PNG"
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    assert (width, height) == (1024, 1024), "entry image must be 1024x1024"
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(ASSET, "/output/entry.png")


if __name__ == "__main__":
    main()

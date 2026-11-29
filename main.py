# main.py — entrypoint for news-image-20261129.
# Writes the front page for Sunday 29 November 2026 to entry.png in the
# output directory. Deterministic: no clock, no network, no randomness.
# The output directory is never chmodded (the grader runs as uid 65534 and
# /output belongs to another user — chmodding it fails the run).
import os
import sys

import hashlib

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import generate


def _verify(path):
    """Read the PNG back and prove it is a whole 1024x1024 RGB image."""
    with Image.open(path) as im:
        im.load()
        if im.format != "PNG" or im.size != (1024, 1024) or im.mode != "RGB":
            raise SystemExit(
                "bad entry image: format=%s size=%s mode=%s"
                % (im.format, im.size, im.mode))
    with open(path, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    return digest


def main():
    out_dir = (
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    generate.build(out_path)
    digest = _verify(out_path)
    print("wrote %s (%d bytes, %d stories, sha256=%s)"
          % (out_path, os.path.getsize(out_path), generate.STORY_COUNT,
             digest))


if __name__ == "__main__":
    main()

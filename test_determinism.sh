#!/bin/sh
# Determinism check for news-image-20261129: main.py must write
# byte-identical entry.png files on two separate runs, and the PNG must
# be a valid 1024x1024 RGB image under 1 MiB.
set -eu
cd "$(dirname "$0")"
A=/tmp/nimg29-det-a
B=/tmp/nimg29-det-b
rm -rf "$A" "$B"
mkdir -p "$A" "$B"
OUTPUT_DIR="$A" python3 main.py
OUTPUT_DIR="$B" python3 main.py
cmp "$A/entry.png" "$B/entry.png" && echo "determinism: byte-identical"
python3 -c "from PIL import Image; im=Image.open('$A/entry.png'); assert im.format=='PNG' and im.size==(1024,1024) and im.mode=='RGB', (im.format, im.size, im.mode); print('png: valid 1024x1024 RGB')"
SIZE=$(stat -c%s "$A/entry.png")
test "$SIZE" -le 1048576 && echo "size: $SIZE bytes (under 1 MiB)"
echo "ALL CHECKS PASSED"

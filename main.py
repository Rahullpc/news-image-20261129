#!/usr/bin/env python3
"""Entry point for the news-image-20261129 poster.

Copies the pre-rendered entry.png sitting next to this file into
$MAKEFUN_OUTPUT_DIR/entry.png (falling back to /output/entry.png).
Standard library only: no rendering, no network, deterministic.

Checks, in order: source exists, is a whole PNG (magic + IEND trailer),
is at most 1 MiB; then copies atomically (temp file + rename) and
verifies the copy's size and sha256 match the source.
"""
import hashlib
import os
import shutil
import sys

MAX_BYTES = 1048576  # 1 MiB
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
PNG_IEND = b"IEND"


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def is_whole_png(path):
    """PNG magic at the start and an IEND chunk at the end."""
    with open(path, "rb") as f:
        head = f.read(len(PNG_MAGIC))
        if head != PNG_MAGIC:
            return False
        f.seek(-12, os.SEEK_END)
        tail = f.read(12)
    return tail[4:8] == PNG_IEND


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("error: entry.png not found next to main.py", file=sys.stderr)
        return 1
    if not is_whole_png(src):
        print("error: entry.png is not a whole PNG file", file=sys.stderr)
        return 1

    size = os.path.getsize(src)
    if size > MAX_BYTES:
        print(f"error: entry.png is {size} bytes, over the 1 MiB limit",
              file=sys.stderr)
        return 1
    src_hash = sha256_of(src)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    tmp = dst + ".tmp"
    shutil.copyfile(src, tmp)
    os.replace(tmp, dst)

    dst_size = os.path.getsize(dst)
    dst_hash = sha256_of(dst)
    if dst_size != size or dst_hash != src_hash:
        print("error: copied file does not match source", file=sys.stderr)
        return 1

    print(f"copied entry.png ({size} bytes, sha256 {src_hash}) -> {dst}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

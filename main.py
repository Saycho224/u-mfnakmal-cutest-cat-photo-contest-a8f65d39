#!/usr/bin/env python3
"""The Roomba Run — Cutest Cat Photo Contest entry.

Copies the entry image (entry.png, shipped in this repository) to the
output directory and verifies the copy is byte-identical via sha256.

Usage: python3 main.py [output_dir]   (default output_dir: /output)
"""

import hashlib
import os
import shutil
import sys

SOURCE = "entry.png"
EXPECTED_SHA256 = "61a2f7eae9c1e4ad306bc47eda4db815bd4d3f241d42c831cc3a570a1391f931"


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def check_gate(path):
    """Mirror the competition gate: whole PNG, <= 1 MiB, 1024x1024."""
    with open(path, "rb") as fh:
        header = fh.read(33)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        print("error: entry.png is not a PNG", file=sys.stderr)
        return False
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    if (width, height) != (1024, 1024):
        print("error: entry.png is %dx%d, expected 1024x1024" % (width, height),
              file=sys.stderr)
        return False
    if os.path.getsize(path) > 1048576:
        print("error: entry.png exceeds 1 MiB", file=sys.stderr)
        return False
    return True


def main():
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, SOURCE)

    if sha256_of(src) != EXPECTED_SHA256:
        print("error: entry.png sha256 mismatch", file=sys.stderr)
        return 1

    if not check_gate(src):
        return 1

    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, SOURCE)
    shutil.copyfile(src, dst)

    if sha256_of(dst) != EXPECTED_SHA256:
        print("error: copied entry.png sha256 mismatch", file=sys.stderr)
        return 1

    print("wrote %s (%d bytes, sha256 %s)" % (dst, os.path.getsize(dst), EXPECTED_SHA256))
    return 0


if __name__ == "__main__":
    sys.exit(main())

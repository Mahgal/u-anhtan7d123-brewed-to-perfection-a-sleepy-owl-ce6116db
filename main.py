"""Brewed to Perfection: A Sleepy Owl Barista's First Latte Art.

Writes entry.png (1024x1024) under MAKEFUN_OUTPUT_DIR (default
/output). The cartoon is committed as assets/entry.png, so grading
needs no image library and two runs are byte-identical: this program
copies the committed bytes after checking them against the gate.

The picture: a tiny owl barista in apron and crooked paper hat,
eyes half shut, caught mid-yawn while pouring steamed milk that
misses the mug entirely — while the foam already holds a proudly
lopsided heart. Steam curls into a crescent moon, the window light
says morning, and every shelf prop (beans, croissant, stacked cups)
sells the cafe without stealing the joke from the owl's face.

The committed PNG is a 256-colour palette version of the drawn
original: 544,924 bytes, inside the 1 MiB gate, no visible banding
at judging size. --selftest pins signature, dimensions, size and a
digest prefix so a swapped asset fails here, not at the gate.
"""
import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "assets", "entry.png")
MAX_BYTES = 1_048_576
DIGEST_PREFIX = "9112780dcea06afb"


def audit():
    with open(SRC, "rb") as fh:
        head = fh.read(33)
    assert head[:8] == b"\x89PNG\r\n\x1a\n", "asset is not a PNG"
    width, height = struct.unpack(">II", head[16:24])
    digest = hashlib.sha256(open(SRC, "rb").read()).hexdigest()
    return {"bytes": os.path.getsize(SRC), "width": width,
            "height": height, "digest": digest}


def main(argv):
    info = audit()
    assert info["bytes"] <= MAX_BYTES, info
    assert (info["width"], info["height"]) == (1024, 1024), info
    assert info["digest"].startswith(DIGEST_PREFIX), info
    if "--selftest" in argv:
        print("selftest ok", info)
        return 0
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    shutil.copyfile(SRC, os.path.join(out, "entry.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

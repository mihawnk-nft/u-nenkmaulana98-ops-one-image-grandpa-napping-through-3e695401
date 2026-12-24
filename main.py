"""Grandpa Napping Through His Own Birthday Surprise.

make.fun entry: writes the bundled artwork to /output/entry.png.
Pure stdlib, no network, deterministic output.
"""

import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "art.jpg")
DST = "/output/entry.png"


def main():
    if not os.path.isfile(SRC):
        raise FileNotFoundError("bundled artwork not found: %s" % SRC)
    size = os.path.getsize(SRC)
    if size > 1024 * 1024:
        raise ValueError("bundled artwork exceeds 1 MiB gate: %d bytes" % size)
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    print("wrote %s (%d bytes)" % (DST, os.path.getsize(DST)))


if __name__ == "__main__":
    main()

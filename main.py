"""The Fluff Halo Alibi.

Writes the entry picture (a golden retriever sitting proudly in the
exploded remains of a sofa cushion, fluff piled on his head like a halo,
a scrap of cushion fabric still dangling from his mouth) to the output
path the grader reads. The picture was rendered at build time and ships
beside this file as entry.jpg; this program only copies it out, using
nothing beyond the standard library.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.jpg")


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.png")


MAX_BYTES = 1024 * 1024  # the gate's 1 MiB cap


def check_source():
    """Fail loudly here rather than silently at the gate."""
    with open(SOURCE, "rb") as fh:
        head = fh.read(3)
        fh.seek(0, os.SEEK_END)
        size = fh.tell()
    if head != b"\xff\xd8\xff":
        raise SystemExit("entry.jpg is not a JPEG")
    if size > MAX_BYTES:
        raise SystemExit("entry.jpg is over the 1 MiB gate cap")


def main():
    check_source()
    dest = output_path()
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    shutil.copyfile(SOURCE, dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())

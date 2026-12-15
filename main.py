#!/usr/bin/env python3
"""Write the entry image to /output/entry.png.

The picture: a chubby grey cat secretly running a tiny late-night ramen
stall, lifting noodles with chopsticks for its one patient customer, a
Shiba Inu who has already put a coin on the counter.

The PNG ships beside this file as entry.png; this program copies it to
/output/entry.png so the grader can read it.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    src = os.path.join(HERE, "entry.png")
    with open(src, "rb") as f:
        header = f.read(8)
    if header != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG file")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")
    os.chmod("/output/entry.png", 0o644)


if __name__ == "__main__":
    main()

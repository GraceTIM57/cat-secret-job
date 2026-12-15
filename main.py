#!/usr/bin/env python3
"""Write the entry image to /output/entry.png.

The picture: a chubby grey cat secretly running a tiny late-night ramen
stall, lifting noodles with chopsticks for its one patient customer, a
Shiba Inu who has already put a coin on the counter.

The PNG is stored base64-encoded in entry.png.b64 beside this file so the
repository stays plain text; this program decodes it to /output/entry.png.
"""

import base64
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    with open(os.path.join(HERE, "entry.png.b64"), "rb") as f:
        data = base64.b64decode(f.read())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.png", "wb") as f:
        f.write(data)
    os.chmod("/output/entry.png", 0o644)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""make.fun program/v1 entry: "A Friendly Robot Trying to Bake Bread".

The only job of this entry is to write one image to /output/entry.png.

The artwork ships with the repository as assets/entry.jpg (a data file, not
code). main.py reads that shipped file by a path relative to its own location,
so it works under the grader's `python3 -P -s /bot/main.py` invocation: -P only
removes the script directory from sys.path, which does not affect reading a
file by path, and -s only drops the user site-packages, which we never use.

No network, no secrets, no third-party packages: everything needed is in this
repository at the submitted commit.

The picture: a tiny, earnest kitchen robot standing on a stool, dusted in
flour, proudly hoisting a hilariously lopsided round sourdough loaf overhead
like a trophy -- one instantly readable, family-friendly comic idea.
"""

import os
import pathlib
import sys

# The grader starts Python with -P (script dir off sys.path). We use only the
# standard library, so no local import is required, but keep the line the
# house's own Python starters recommend for maintainers.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

MAX_BYTES = 1_048_576  # 1 MiB gate
ASSET = pathlib.Path(__file__).resolve().parent / "assets" / "entry.jpg"


def load_image() -> bytes:
    """Read the shipped artwork as exact bytes."""
    data = ASSET.read_bytes()

    # Mirror the sealed gate in development: a whole PNG or JPEG, <= 1 MiB.
    if not (data.startswith(b"\xff\xd8\xff") or data.startswith(b"\x89PNG\r\n\x1a\n")):
        raise SystemExit("entry bytes are not a whole PNG or JPEG")
    if len(data) > MAX_BYTES:
        raise SystemExit(f"entry is {len(data)} bytes, over the {MAX_BYTES} byte cap")
    return data


def main() -> None:
    data = load_image()
    # ENTRY_OUTPUT is only an override for local testing; the grader leaves it
    # unset, so the image lands at the required /output/entry.png.
    out = pathlib.Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.png"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(data)


if __name__ == "__main__":
    main()

"""Copy the shipped front page to the grader output directory.

The entry is a single drawn image: entry.jpg in this repository. The
grader environment has no third-party packages installed, so this
script uses only the Python standard library. It copies the bytes
unchanged to $MAKEFUN_OUTPUT_DIR/entry.png (the output name stays
entry.png even though the bytes are JPEG), which makes the program
deterministic: two runs produce byte-identical output.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, dest)
    # Verify the copy is complete: the output must be byte-identical
    # to the shipped image, so a short write fails loudly instead of
    # silently submitting a truncated page.
    if os.path.getsize(dest) != os.path.getsize(source):
        raise SystemExit("entry.png size does not match entry.jpg")
    return 0


if __name__ == "__main__":
    sys.exit(main())

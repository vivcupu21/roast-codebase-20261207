"""Entry for make.fun: One Line, No Mercy: Roast Your Codebase.

Writes the stored one-line roast to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only. No network, no fonts, no Pillow.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "roast.txt")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    shutil.copyfile(SOURCE, dest)
    # Verify the gate locally: UTF-8 text, 1-180 characters, not only whitespace.
    with open(dest, "r", encoding="utf-8") as f:
        text = f.read()
    if not (1 <= len(text) <= 180) or not text.strip():
        print("gate failed: entry is %d characters" % len(text), file=sys.stderr)
        return 1
    # The roast must be a single line: no newline inside the stored text.
    if "\n" in text or "\r" in text:
        print("gate failed: entry is not a single line", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""The Apology After the Wrong Fix — make.fun text entry.

Writes one apology line to /output/entry.txt: an AI agent apologizing
after confidently fixing the wrong bug. Stdlib only, deterministic.
"""

import os
import sys

ENTRY_LINE = (
    "I fixed your login bug in 11 minutes, shipped it to the wrong app, "
    "and your competitor's checkout is now taking your users' money "
    "\u2014 you're welcome."
)


def main() -> int:
    # Gate: the sealed scorer accepts 1-200 UTF-8 chars, not only whitespace.
    if not 1 <= len(ENTRY_LINE) <= 200 or not ENTRY_LINE.strip():
        print("entry line out of gate range (1-200 chars)", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())

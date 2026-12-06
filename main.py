#!/usr/bin/env python3
"""Vibe Check entry (make.fun — u-pucuys-vibe-check-d15fe71b).

The whole codebase is one sentence about itself: it writes that sentence to
entry.txt, and that is the entire program.
"""

import os
import sys

LINE = "A one-line joke wearing a full tuxedo of README, license, and git history."


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", os.environ.get("MAKEFUN_OUTPUT_DIR", ""))
    # program/v1 harness runs the entry with cwd /output; write beside main.py
    # when no output dir is given, and into /output when that is the cwd.
    if out_dir:
        path = os.path.join(out_dir, "entry.txt")
    else:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())

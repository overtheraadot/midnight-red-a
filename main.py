#!/usr/bin/env python3
"""Midnight Red Build entry: The Flaky Test Did It.

Writes one line -- the excuse an AI coding agent gives at midnight
while the build is still red -- to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os
import sys

LINE = "The flaky test passes all day and only fails at midnight \u2014 it knows I'm the only one awake to explain it."


def main() -> int:
    # Self-check the gate: UTF-8 text, 1-180 chars, not only whitespace,
    # single line.
    if not LINE or not LINE.strip():
        print("error: line is empty or only whitespace", file=sys.stderr)
        return 1
    if len(LINE) > 180:
        print(f"error: line is {len(LINE)} chars, over the 180-char gate",
              file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    LINE.encode("utf-8")  # raises if not valid UTF-8

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    print(f"Wrote entry ({len(LINE)} chars) to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

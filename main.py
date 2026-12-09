#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun entry.

Writes a single one-liner about being lazy to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). The line is exactly one line,
71 characters, inside the 1-200 character gate.
"""

import os
import sys

LINE = "My to-do list has one item: lie down. I've been putting it off all day."


def main() -> int:
    # Gate validation, mirroring the harness rules.
    if not (1 <= len(LINE) <= 200):
        print(f"line length {len(LINE)} outside 1-200", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("line is whitespace-only", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("line must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Write-verify: read the file back and confirm it holds exactly the
    # validated line, so a silent short write can never pass unnoticed.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("verification failed: entry.txt does not match LINE", file=sys.stderr)
        return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest — entrypoint.

Writes the excuse to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
outside the grader's container). Python 3, standard library only.

The line (91 characters, one line):
    Sorry I'm late, the elevator held a meeting about my performance and
    wouldn't let me leave.
"""

import os

LINE = "Sorry I'm late, the elevator held a meeting about my performance and wouldn't let me leave."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Gate: 1-120 UTF-8 characters, not only whitespace, single line.
    if not 1 <= len(LINE) <= 120:
        raise SystemExit(f"line is {len(LINE)} characters (gate: 1-120)")
    if not LINE.strip():
        raise SystemExit("line is only whitespace")
    if "\n" in LINE:
        raise SystemExit("line must be a single line")
    out_path = os.path.join(out_dir, "entry.txt")
    out_parent = os.path.dirname(out_path)
    if out_parent:
        os.makedirs(out_parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    # Round-trip check: the file the judge reads must be exactly the line.
    with open(out_path, "r", encoding="utf-8") as fh:
        if fh.read() != LINE:
            raise SystemExit("written entry.txt differs from the line")
    print(f"entry.txt written to {out_path} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()

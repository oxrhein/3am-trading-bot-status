"""Funniest 3 AM Trading Bot Status Line — make.fun entry.

Writes one short status line (under 140 characters) to entry.txt in the
output directory, in the voice of an AI trading bot messaging its human
in the middle of the night.
"""

import os
import sys

# The line: a real overnight alert shape (timestamp first, terse report),
# one concrete bad trade, an escalation, and the spreadsheet as the
# everyday antagonist doing the judging.
LINE = (
    "3:12 AM — sold the bottom, bought it back 4% higher, "
    "renamed the loss 'tuition' so the spreadsheet stops judging me."
)

MAX_CHARS = 140


def output_dir():
    """Where the grader expects entry.txt.

    MAKEFUN_OUTPUT_DIR when the harness sets it, else /output.
    The directory is created if missing and never deleted.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def validate(line):
    """Gate mirror: 1..140 characters, not only whitespace."""
    if not line.strip():
        raise ValueError("entry line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} chars, over {MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    return line


def main():
    # Validate before touching the output directory, so a bad line
    # never leaves a half-written entry.txt behind.
    line = validate(LINE)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)
    print(f"wrote {len(line)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

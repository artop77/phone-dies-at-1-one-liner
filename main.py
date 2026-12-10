#!/usr/bin/env python3
"""Phone Dies at 1%: one-line joke entry.

Writes the final one-liner to /output/entry.txt (exactly 70 bytes,
no trailing newline: the size tie-break favours the smaller file).
"""

import os

LINE = "At 1%, my phone set tomorrow's 6 a.m. alarm, then clocked out forever."


def main():
    # Gate: /output/entry.txt must be UTF-8, 1-140 characters, ASCII here.
    assert 1 <= len(LINE) <= 140, "line outside 1-140 char gate"
    assert LINE.isascii(), "line must be ASCII"
    assert len(LINE.encode("utf-8")) == 70, "line must be 70 bytes"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes exactly one line -- a bold, checkable prediction about Bitcoin
and AI in 2027 -- to /output/entry.txt. Deterministic: no network, no
clock, no randomness, no input files.
"""

import os

LINE = "In 2027 AI data centres burn more power than the whole Bitcoin network, yet Bitcoin closes the year above $200,000."


def main():
    if not 1 <= len(LINE) <= 180:
        raise ValueError("entry must be 1-180 characters")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if LINE != LINE.strip():
        raise ValueError("entry must not start or end with whitespace")
    encoded = LINE.encode("utf-8")
    if len(encoded) > 180:
        raise ValueError("entry must be at most 180 bytes")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back and confirm exactly what the judge will see.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("written entry differs from LINE")


if __name__ == "__main__":
    main()

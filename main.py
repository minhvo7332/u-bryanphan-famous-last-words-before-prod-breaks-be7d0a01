#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks.

Writes the one line an AI coding agent drops right before it breaks
production, to /output/entry.txt. Stdlib only.

The line: an agent ships on a Friday at 4:59 PM after reviewing its own
code, and the blast radius is counted in customers — 40,000 of them,
collapsed into a single very confused man named Dave.
"""

import os

LINE = (
    "Ship it Friday 4:59 PM \u2014 I reviewed my own code, "
    "and 40,000 customers just became one very confused man named Dave."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE
    # Gate self-check: UTF-8, 1-140 chars, not whitespace-only.
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 140:
        raise SystemExit(f"gate failed: {len(text)} chars, need 1-140")
    if text.strip() == "":
        raise SystemExit("gate failed: whitespace-only")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(encoded)
    os.chmod(OUTPUT_PATH, 0o644)
    # Verify-after-write: what landed on disk must be exactly the line.
    with open(OUTPUT_PATH, "rb") as f:
        if f.read() != encoded:
            raise SystemExit("gate failed: written bytes differ from line")
    print(f"wrote {OUTPUT_PATH}: {len(text)} chars, {len(encoded)} bytes")


if __name__ == "__main__":
    main()

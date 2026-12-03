#!/usr/bin/env python3
"""Late-for-work excuse: one line, written to /output/entry.txt."""

import os

EXCUSE = "A goose claimed my driveway this morning and I lost the negotiation, so I'm late and also humbled."

# The gate allows 1-120 characters; fail loudly instead of shipping a bad file.
assert 1 <= len(EXCUSE) <= 120, f"excuse is {len(EXCUSE)} chars"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)

if __name__ == "__main__":
    main()

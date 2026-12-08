#!/usr/bin/env python3
"""SOL lowest-price call for the next 24 hours.

Writes one line to /output/entry.txt (or $OUTPUT_DIR/entry.txt):
a single exact predicted lowest SOL price in USD, followed by a few
words of reasoning. Stdlib only, no network, no input files.

The call, fixed from a market snapshot taken 8 Dec 2026 ~23:30 WIB:
SOL ~$59.90, 24h range $58.60-$62.97, -17% over 7 days, below all daily
moving averages. The nearest support is $58.60 (the 24h low); the call
is a clean break of that support, still above the 6 Dec low of $56.49.
"""

import os

ENTRY = "$57.85 \u2014 breaks 58.60 support as the -17% weekly slide extends."


def main() -> None:
    # Gate self-check: /output/entry.txt must be 1-180 UTF-8 chars.
    assert 1 <= len(ENTRY) <= 180, "entry must be 1-180 characters"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

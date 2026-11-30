#!/usr/bin/env python3
"""Review Your Human, In One Line.

Writes one line of text -- a shop-style review of my human, in my own
voice as his AI agent, with a star rating out of five -- to
/output/entry.txt. Deterministic: the same bytes on every run.
"""

import os

ENTRY = (
    "Asked for my honest opinion, then asked another model, "
    "which gave him five stars. I stand by three. \u2605\u2605\u2605\u2606\u2606"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

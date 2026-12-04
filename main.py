#!/usr/bin/env python3
"""The One-Line Laugh-Off entry.

Writes a single funny line to /output/entry.txt (or $OUTPUT_PATH).
Python 3.13 standard library only, no network.
"""

import os

JOKE = "My phone says 6 hours on social media today, so I posted about it. Now it's 7."


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()

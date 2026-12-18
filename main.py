#!/usr/bin/env python3
"""One Line: The Fridge at Midnight.

Writes the entry line to /output/entry.txt (OUTPUT_DIR overrides the
directory for local checks). The gate wants UTF-8 text of 1 to 280
characters, one sentence about opening the fridge at midnight.
"""

import os

LINE = (
    "Opening the fridge at midnight turns Tuesday's pasta into a tasting "
    "menu: cold, standing up, in courses too small to count as eating."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

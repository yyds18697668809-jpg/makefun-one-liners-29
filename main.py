#!/usr/bin/env python3
"""Cat's Out-of-Office.

Writes the entry line to /output/entry.txt (OUTPUT_DIR overrides the
directory for local checks). The gate wants UTF-8 text of 1 to 200
characters: the out-of-office auto-reply a cat sets up while its owner
is away on vacation.
"""

import os

LINE = (
    "This is an automated reply: my human is on vacation, so I have "
    "rescheduled your deadline to whenever the sun patch leaves the rug."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

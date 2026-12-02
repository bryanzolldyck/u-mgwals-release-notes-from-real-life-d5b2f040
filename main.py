#!/usr/bin/env python3
"""Release Notes From Real Life — make.fun entry.

Writes a brutally honest release-notes line about a midnight fridge
check to /output/entry.txt.
"""

import os

ENTRY_LINE = "v3.1.0: Fixed midnight fridge check (BUG-0114); opened 01:14, closed 01:14, contents unchanged since Tuesday. Still no snacks."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()

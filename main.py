#!/usr/bin/env python3
"""Release Notes From Real Life — one brutally honest changelog line."""
import os

ENTRY = "v3.1.0: Fixed midnight fridge check (BUG-0114); opened 01:14, closed 01:14, contents unchanged since Tuesday. Still no snacks."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()

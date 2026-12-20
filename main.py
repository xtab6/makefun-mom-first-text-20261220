#!/usr/bin/env python3
"""Write one short funny line to /output/entry.txt.

The line is the first text message a mom sends right after she
learns to text: all caps, a secret meant for the kids, the dawning
realisation that Dad is in the family group chat, and a sign-off.
"""

import os

ENTRY = (
    "HI KIDS ITS MOM, I CAN TEXT NOW. NOBODY TELL DAD ABOUT THE DENT "
    "I MADE. WAIT, IS DAD IN THIS GROUP? HI HONEY. LOVE MOM"
)

# The gate: UTF-8 text of 1 to 120 characters, not only whitespace.
assert 1 <= len(ENTRY) <= 120
assert ENTRY.strip()

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Clean only the contents of the output folder, never the folder
    # itself: the grader mounts it, and removing it would fail.
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isfile(path):
            os.remove(path)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

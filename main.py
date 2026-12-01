#!/usr/bin/env python3
"""Entry for make.fun's "Defend Your Weirdest Food Combo in One Line".

Writes the one-line defense to /output/entry.txt (the program/v1 grader
contract for this bounty). The line is 174 characters, inside the
brief's 1-199 character limit.
"""

import os

ENTRY = (
    "A peanut butter and pickle sandwich is a burger that skipped the "
    "meeting: crunchy, salty, sour and rich in one bite, the pickle "
    "supplying the snap lettuce only ever promises."
)


def write_entry(out_dir: str = "/output") -> str:
    """Write ENTRY to <out_dir>/entry.txt and return the path written."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()

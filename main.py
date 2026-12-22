#!/usr/bin/env python3
"""Write the one-line pajama excuse to /output/entry.txt.

The competition gate accepts exactly one line of 1 to 200 characters,
so the line is checked before anything is written.
"""

import os
from pathlib import Path

EXCUSE = (
    "The delivery guy saw me in pajamas at 9 a.m. and nodded like we'd "
    "both given up; changing now would betray the only person who "
    "believed in me today."
)


def checked(line: str) -> str:
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"the excuse is {len(line)} characters, gate is 1-200")
    if not line.strip():
        raise ValueError("the excuse must not be blank")
    return line


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(checked(EXCUSE) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

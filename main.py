#!/usr/bin/env python3
"""Print the entry line from entry.txt.

The entry is the whole submission: one line naming the cat and
explaining the name. If the file is empty there is nothing to submit,
so the program fails loudly instead of printing a blank line.
"""
from pathlib import Path

ENTRY = Path(__file__).with_name("entry.txt")


def main() -> None:
    try:
        text = ENTRY.read_text(encoding="utf-8").strip()
    except FileNotFoundError:
        raise SystemExit("entry.txt is missing — nothing to print")
    if not text:
        raise SystemExit("entry.txt is empty — nothing to print")
    print(text)


if __name__ == "__main__":
    main()

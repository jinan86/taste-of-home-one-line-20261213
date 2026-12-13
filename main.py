#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — make.fun entry.

Writes a single line (a home dish plus one concrete trick that makes it
taste like home) to /output/entry.txt as UTF-8.

Stdlib only, no network access.
"""

from pathlib import Path

ENTRY = (
    "Auntie's soto ayam: I pour shallots sizzling in coconut oil over "
    "the steaming bowl so they crackle — Grandpa calls the first "
    "spoonful 'kitchen rent' and always pays twice."
)

OUTPUT_PATH = Path("/output/entry.txt")


def validate(entry: str) -> str:
    """Return the entry stripped of surrounding whitespace, or raise.

    The harness expects exactly one line of 1-200 characters, UTF-8,
    and not whitespace only — so every one of those rules is checked
    here before anything is written to disk.
    """
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    line = entry.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace only")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if "\t" in line:
        raise ValueError("entry must not contain tab characters")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    # Raises UnicodeEncodeError if the line is not valid UTF-8 text.
    line.encode("utf-8")
    return line


def main() -> None:
    line = validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

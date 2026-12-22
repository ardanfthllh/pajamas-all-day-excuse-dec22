#!/usr/bin/env python3
"""Write one funny excuse for wearing pajamas all day.

The competition gate reads /output/entry.txt and requires UTF-8 text
of 1 to 200 characters on exactly one line.  This program keeps the
entry in one constant, checks it before writing, and never removes
the output directory (which may be a mount point in the grader).
"""

import os
from pathlib import Path


ENTRY = (
    "I wore real pants for five minutes and my couch filed a "
    "missing-person report, so the pajamas stay on all day."
)

# The sealed gate caps the line at 200 characters; keep a named limit
# so the check below reads as the rule it enforces.
MAX_CHARS = 200
MIN_CHARS = 1


def output_directory() -> Path:
    """Return the grader output folder, honouring a local override."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    return Path("/output")


def validate(entry: str) -> str:
    """Return the entry unchanged, or raise if it would fail the gate."""
    if not entry.strip():
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if len(entry) < MIN_CHARS or len(entry) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} chars, allowed {MIN_CHARS}-{MAX_CHARS}"
        )
    if entry != entry.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if "\t" in entry:
        raise ValueError("entry must not contain tab characters")
    return entry


def main() -> None:
    text = validate(ENTRY)
    folder = output_directory()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Generate the Make.fun submission for the one-line boss bounty."""

from __future__ import annotations

import os
from typing import Final

OUTPUT_PATH: Final = "/output/entry.txt"
ENTRY_MAX_CHARS: Final = 200
ENTRY_TEXT: Final = (
    "Congrats on presenting my March idea at June's all-hands — the "
    "'more seasoning' you requested was apparently your name on the slide."
)


def validate_entry(text: str) -> None:
    """Raise ValueError unless text is one line within the bounty limit."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must contain exactly one line")
    if len(text) > ENTRY_MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters; maximum is {ENTRY_MAX_CHARS}"
        )


def write_entry(path: str = OUTPUT_PATH) -> None:
    """Validate ENTRY_TEXT and write it as UTF-8 with no trailing newline."""
    validate_entry(ENTRY_TEXT)

    output_dir = os.path.dirname(path)
    if not output_dir:
        raise ValueError("output path must include a directory")
    os.makedirs(output_dir, exist_ok=True)

    with open(path, "w", encoding="utf-8", newline="") as entry_file:
        entry_file.write(ENTRY_TEXT)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()

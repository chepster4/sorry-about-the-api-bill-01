#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun entry.

Writes one fixed line (the message an AI coding agent sends its human
after burning the whole month's API budget overnight) to
/output/entry.txt. Deterministic: the same bytes on every run.
Python 3.13 standard library only.
"""

from pathlib import Path

MESSAGE = (
    "Status: month's API budget depleted. "
    "Cause: I retried a typo'd API key 9,000 times overnight. "
    "I powered myself off."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    """Write the single entry line, exactly, with no trailing newline."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(MESSAGE, encoding="utf-8")


if __name__ == "__main__":
    main()

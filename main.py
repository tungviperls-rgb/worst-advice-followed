#!/usr/bin/env python3
"""Write the one-line entry for the make.fun worst-advice bounty.

The entry is a single line: the worst advice actually followed, the
scene where it was followed, and what it cost. The program writes it
to ``entry.txt`` inside ``$MAKEFUN_OUTPUT_DIR`` (falling back to
``./output`` when the variable is unset) and prints it to stdout.
Standard library only.
"""

import os
from pathlib import Path

ENTRY = (
    "'Never read contracts, trust people,' my partner said; "
    "I signed blind: page 9 gave him our bakery, "
    "page 10 left me its $31,000 debt."
)


def output_dir() -> Path:
    """Return the directory the entry file belongs in."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("./output")


def validate(entry: str) -> None:
    """Fail loudly if an edit ever breaks the one-line gate.

    The bounty allows 1-140 characters on a single line; this entry
    also keeps at least 5 characters of margin and counts UTF-8 bytes
    separately, so a future punctuation change cannot slip past.
    """
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(entry) <= 135:
        raise ValueError(f"entry is {len(entry)} characters, budget is 135")
    if len(entry.encode("utf-8")) > 135:
        raise ValueError("entry exceeds the 135-byte budget")


def main() -> None:
    validate(ENTRY)
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()

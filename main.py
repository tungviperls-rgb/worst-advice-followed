#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed.

Writes the single-line entry to entry.txt in MAKEFUN_OUTPUT_DIR
(or /output, falling back to ./output when /output is unavailable).
"""

import os
import stat

ENTRY = (
    "Dad said 'never pay a plumber, YouTube it': three tutorials later, "
    "I paid one $4,800 to un-flood my kitchen at 2 a.m."
)

MAX_CHARS = 140
MAX_BYTES = 140


def validate(entry):
    """Check the entry fits the 1-140 gate and stays on one clean line."""
    if not entry or not entry.strip():
        raise ValueError("entry is empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "  " in entry:
        raise ValueError("entry has a double space")
    if "\t" in entry:
        raise ValueError("entry contains a tab character")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry exceeds {MAX_CHARS} characters")
    if len(entry.encode("utf-8")) > MAX_BYTES:
        raise ValueError(f"entry exceeds {MAX_BYTES} UTF-8 bytes")
    # The brief demands both the bad advice and what it cost: require an
    # attributed quote ("said '...'") and a concrete dollar cost.
    if " said '" not in entry or "$" not in entry:
        raise ValueError("entry must name who gave the advice and its cost")


def resolve_output_dir():
    """Return MAKEFUN_OUTPUT_DIR, else /output, else ./output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        os.makedirs(env_dir, exist_ok=True)
        return env_dir
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write-probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("")
        os.remove(probe)
        return "/output"
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main():
    validate(ENTRY)
    output_dir = resolve_output_dir()
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(ENTRY)


if __name__ == "__main__":
    main()

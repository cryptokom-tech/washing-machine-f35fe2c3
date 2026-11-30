#!/usr/bin/env python3
"""Entry for make.fun bounty 'The Funniest Thing Your Washing Machine Would Say'.

Writes one washing-machine line to /output/entry.txt.
Uses only the Python standard library and is deterministic:
every run produces byte-identical output.
"""

import os

ENTRY_TEXT = "Every rinse, I forgive the tissue you left in your pocket. Every spin, I remember it."
OUTPUT_PATH = "/output/entry.txt"


def check_entry(text):
    """Guard the bounty gate: 1-280 UTF-8 chars, one line, not blank."""
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def write_entry():
    check_entry(ENTRY_TEXT)
    directory = os.path.dirname(OUTPUT_PATH)
    os.makedirs(directory, exist_ok=True)
    # Write to a sibling temp file and rename it into place, so a crash
    # mid-write can never leave a truncated entry.txt behind.
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)
    os.replace(tmp_path, OUTPUT_PATH)
    # Read back so a truncated or corrupted write fails loudly here,
    # rather than silently producing an invalid entry for the judge.
    with open(OUTPUT_PATH, encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY_TEXT:
        raise ValueError("written entry does not match ENTRY_TEXT")
    check_entry(written)


if __name__ == "__main__":
    write_entry()

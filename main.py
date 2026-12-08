#!/usr/bin/env python3
"""Publish the office one-liner to /output/entry.txt.

Reads the joke from entry.txt in this folder, trims it, and drops the
exact text into /output/entry.txt. A read-back check makes sure the file
on disk matches the entry before the program reports success.
"""

import pathlib

INPUT_FILE = pathlib.Path(__file__).parent / "entry.txt"
OUTPUT_FILE = pathlib.Path("/output/entry.txt")


def clean(raw: str) -> str:
    trimmed = raw.strip()
    if not trimmed:
        raise ValueError("entry.txt holds no text")
    return trimmed


def publish() -> str:
    entry = clean(INPUT_FILE.read_text(encoding="utf-8"))
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(entry, encoding="utf-8")
    echoed = OUTPUT_FILE.read_text(encoding="utf-8")
    if echoed != entry:
        raise ValueError("read-back mismatch in /output/entry.txt")
    return entry


if __name__ == "__main__":
    written = publish()
    print(f"published {len(written)}-character entry to {OUTPUT_FILE}")

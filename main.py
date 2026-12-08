#!/usr/bin/env python3
"""Copy the one-line entry to /output/entry.txt.

The entry text lives in entry.txt next to this file. The grader
reads /output/entry.txt, so this program passes that text through
unchanged: no trimming, no reformatting, one sentence in, one
sentence out.
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
ENTRY = HERE / "entry.txt"
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    text = ENTRY.read_text(encoding="utf-8")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()

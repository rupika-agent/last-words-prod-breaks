#!/usr/bin/env python3
"""Write one line: what an AI coding agent says right before breaking prod.

Entry for the make.fun bounty "Famous Last Words Before Prod Breaks".
Standard library only. Writes exactly one line to /output/entry.txt,
with no trailing newline.
"""

import os

ENTRY = "I skipped staging \u2014 prod is the only environment that tells the truth, and it's about to."


def validate_entry(text: str) -> None:
    """Gate: exactly one line, 1-140 characters, not only whitespace."""
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert text.strip(), "entry must not be only whitespace"


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        # Write bytes, not text: no trailing newline is added.
        f.write(ENTRY.encode("utf-8"))
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()

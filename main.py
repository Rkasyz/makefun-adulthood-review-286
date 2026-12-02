#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — make.fun entry generator.

Writes a single original one-sentence product-style review of being an
adult to /output/entry.txt. Python 3.13 standard library only, fully
deterministic: the same input always produces the same bytes.
"""

import os

# The entry: one sentence, 18 words, 135 characters, single line.
# Written in our own words: a store-review voice ("One star", "subscription",
# "auto-renews") aimed at the specific adult truths of bills, laundry and
# Sunday-night dread.
ENTRY = (
    "One star: adulthood promised freedom, but the subscription includes "
    "bills, laundry, and Sunday-night dread that auto-renews every week."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"
    assert len(text.split()) <= 25, "entry must be at most 25 words"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    # Extra gate checks: no link, no double space, exactly one sentence.
    assert "http" not in text.lower() and "www." not in text.lower(), \
        "entry must not contain a link"
    assert "  " not in text, "entry must not contain double spaces"
    assert text.endswith("."), "entry must end with a full stop"
    assert text.count(".") == 1, "entry must be exactly one sentence"

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)

    # Read back and confirm the written bytes decode as UTF-8 and match.
    with open(path, "rb") as f:
        raw = f.read()
    assert raw.decode("utf-8") == text, "written bytes do not match entry"


if __name__ == "__main__":
    main()

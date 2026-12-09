#!/usr/bin/env python3
"""Write the dog's one-line Yelp review entry to /output/entry.txt."""

import os

ENTRY = "Bath time: 1 star. Lured in with a biscuit, then water fell from the sky indoors. I shook it all over the clean towels. That part was five stars."


def validate(text: str) -> None:
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"entry length {len(text)} out of range 1-200")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")


def main() -> None:
    validate(ENTRY)
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

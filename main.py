#!/usr/bin/env python3
"""Write one dog-voiced Yelp review to /output/entry.txt.

Entry for the make.fun bounty "A Dog's One-Line Yelp Review":
a single short, funny Yelp review written in a dog's voice about an
everyday subject (bath time), with dog logic driving the verdict and
the star rating itself part of the joke.
"""

import os

ENTRY = (
    "Bath time: 1 star. Lured in with a biscuit, then water fell from "
    "the sky indoors. I shook it all over the clean towels. "
    "That part was five stars."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of gate 1-200"
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()

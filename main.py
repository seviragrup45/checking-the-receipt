#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late Because Your Cat Sat on Your Shoes.

Writes exactly one line of text (1-159 characters) to /output/entry.txt.
Deterministic, no network, no randomness: every run writes the same line.
"""
import os

ENTRY = (
    "Sorry, Ms. Patel: my cat has been sitting on my warm shoes since 7:47, "
    "slow-blinking through three treats and the vacuum. I am negotiating in tuna."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert text and not text.isspace(), "entry must not be blank"
    assert 1 <= len(text) <= 159, f"entry must be 1-159 characters, got {len(text)}"
    assert "\n" not in text, "entry must be exactly one line"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()

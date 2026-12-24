#!/usr/bin/env python3
"""Competition entry generator for:
"The Funniest One-Line Excuse for Being Late Because Your Cat Sat on Your Shoes."

Writes a single UTF-8 line (1-159 chars, non-blank) to
$MAKEFUN_OUTPUT_DIR/entry.txt (defaults to /output/entry.txt).
"""
import os
from pathlib import Path

LIMIT = 159

ENTRY = (
    "Sorry, Ms. Patel: I'm in dress socks. My cat is sitting on both loafers, "
    "disputing the breakfast she ate at 6:12. I paid in tuna. She is checking the receipt."
)


def validate(line: str) -> str:
    """Ensure the entry is a non-blank single UTF-8 line within 1-159 characters."""
    if not isinstance(line, str):
        raise TypeError("entry must be a str")
    text = line.strip()
    if not text:
        raise ValueError("entry must not be empty or whitespace-only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > LIMIT:
        raise ValueError(f"entry exceeds {LIMIT} characters (got {len(text)})")
    text.encode("utf-8")
    return text


def main() -> None:
    text = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_file = output_dir / "entry.txt"
    entry_file.write_text(text + "\n", encoding="utf-8", newline="\n")
    print(f"wrote {entry_file} ({len(text)} chars)")


if __name__ == "__main__":
    main()

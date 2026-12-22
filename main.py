#!/usr/bin/env python3
"""Empty Mug, 3 PM: one text, 160 characters.

Writes a single text message from an empty desk mug begging its owner
for an afternoon refill at 3 PM, to /output/entry.txt.
Standard library only.
"""

import os

ENTRY = (
    "Day 214 of holding your coffee. It's 3 PM, I'm empty, and you're "
    "sipping water like we never happened. Refill me or set me free."
)


def validate(text: str) -> str:
    """Gate check: UTF-8 text of 1 to 160 characters, not only whitespace."""
    if not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > 160:
        raise ValueError(f"entry is {len(text)} characters, over the 160 limit")
    text.encode("utf-8")  # raises if not encodable
    return text


def main() -> None:
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

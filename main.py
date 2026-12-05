#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "Gold or Bitcoin: One Line, One Year Out": Chosen over a Bitcoin fixed-supply line (the recycled digital-gold slogan, and silent about this week's fall) and a gold '5,000 years' line (a slogan with no mechanism): the gold line is anchored in this week's live evidence — gold rose about 1.9% to $3,795/oz on 2026-12-05 while Bitcoin fell by roughly a quarter in a week — and in custody and liquidity terms (no network, password or next buyer needed).
Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path

LINE = 'Gold: it rose this week while Bitcoin fell by a quarter, and a store of value needing no network, password or next buyer passes the test.'
TEXT = LINE + "\n"
MAX_CHARS = 140


def validate(text: str) -> None:
    body = text[:-1] if text.endswith("\n") else text
    if not (1 <= len(body) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    if not body.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in body or "\r" in body:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()

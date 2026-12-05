"""Gold or Bitcoin: One Line, One Year Out.

Deterministic entry writer for the make.fun sprint.
This line was chosen because it picks gold plainly and defends the
pick with both recent evidence and a durable test: a store of
value that needs no network, password, or next buyer still holds
its value when the speculative alternative is falling hard.
"""

import os
from pathlib import Path

LINE = "Gold: it rose this week while Bitcoin fell by a quarter, and a store of value needing no network, password or next buyer passes the test."
TEXT = LINE + "\n"
MAX_CHARS = 140


def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("text must not be empty or whitespace-only")
    if "\n" in text or "\r" in text:
        raise ValueError("text must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("text length out of range")


def main() -> None:
    validate(LINE)
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError("LINE length out of range")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()

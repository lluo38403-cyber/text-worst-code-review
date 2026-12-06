#!/usr/bin/env python3
"""Entry writer for The Worst Sentence in a Code Review.

Running this script produces the competition entry at /output/entry.txt.
"""

from pathlib import Path

ENTRY = "I approved it without reading the diff — the variable names looked confident."
OUTPUT = Path("/output/entry.txt")


def write_entry() -> Path:
    if not ENTRY.strip():
        raise ValueError("entry text must not be empty")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")
    return OUTPUT


def verify_entry(path: Path) -> None:
    """Read the file back and confirm it matches the entry exactly."""
    saved = path.read_text(encoding="utf-8")
    if saved != ENTRY:
        raise SystemExit(f"entry mismatch: {path} does not match ENTRY")


if __name__ == "__main__":
    path = write_entry()
    verify_entry(path)
    words = len(ENTRY.split())
    print(f"wrote {len(ENTRY)} characters ({words} words) to {path} and verified it")

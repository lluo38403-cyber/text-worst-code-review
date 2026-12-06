"""The Worst Sentence in a Code Review.

Writes the entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Gate: one line: the single worst sentence someone could hear in a code review. Basis: Specific to real review work (the diff, variable names) and sounds exactly like something a person would actually say.
"""

import os

ENTRY = 'I approved it without reading the diff — the variable names looked confident.'

assert ENTRY.strip() and "\n" not in ENTRY
assert ENTRY == ENTRY.strip()


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

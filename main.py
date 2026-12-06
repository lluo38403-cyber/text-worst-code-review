"""The worst sentence in a code review.
Confident variable names are not a code review.
"""
import os

ENTRY = "I approved it without reading the diff — the variable names looked confident."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as out:
    out.write(ENTRY)
    out.flush()

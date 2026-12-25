#!/usr/bin/env python3
"""Write the one-line 2030 prediction to /output/entry.txt.

Deterministic, stdlib only: the same 133-character line, byte-identical
on every run, inside the 1-180 character gate. The prediction is one
eerie, ordinary detail of daily life in 2030: a dead grandmother's AI
still calls every birthday, three years after her funeral, and the
punchline lands last -- hanging up feels like killing her twice.
Eerie plausibility first, then wit, then quotability, per the brief.
"""
import os

ENTRY = (
    "In 2030, Grandma's AI will still call every birthday, three years "
    "after her funeral, and hanging up will feel like killing her twice."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

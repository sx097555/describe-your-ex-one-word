#!/usr/bin/env python3
"""Describe Your Ex in One Word — make.fun entry.

The verdict is a single word: Recalled.

Why it lands: a recall is the manufacturer's official judgment that a
product is defective and has to come back. One word, and it says the ex
was faulty from the factory, not worth keeping, and already returned.

The program writes exactly that one word to /output/entry.txt (and prints
it). Nothing else is attached to the entry.
"""

import os

WORD = "Recalled"

OUTPUT_PATH = "/output/entry.txt"

WHY = (
    "A recall is not a breakup, it is a warranty claim: the manufacturer "
    "admitting the product was defective from the factory. One word says "
    "the ex was faulty from the factory, unsafe to keep, and already sent back."
)


def main() -> None:
    assert WORD and " " not in WORD, "entry must be a single word"
    assert len(WORD) <= 111, f"word is {len(WORD)} chars, must be at most 111"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(WORD)
    print(WORD)


if __name__ == "__main__":
    import sys

    if "--why" in sys.argv:
        print(WHY)
    else:
        main()

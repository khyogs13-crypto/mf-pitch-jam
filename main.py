#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam entry.

Writes one original four-line game pitch to /output/entry.txt:
Name, Hook (one sentence), Core loop (first 30 seconds), Why replay.
The pitch is fixed text decided for this entry; the program's job is to
emit it deterministically, exactly four lines, within 120 words and
800 characters, as the bounty gate requires.
"""

import os
import sys

PITCH_LINES = [
    "Last Soup on Earth",
    "The world ended, but the soup kitchen is still open \u2014 and tonight's "
    "customers are hungry ghosts, robots, and one very picky time traveller.",
    "In the first thirty seconds you take an order, grab three ingredients "
    "from a pantry that is never stocked the same way twice, stir the pot, "
    "and serve before the customer's patience meter runs out.",
    "Every run deals a new crowd with new cravings, a new pantry, and new "
    "memories to earn; each memory unlocks a recipe, so no two nights \u2014 "
    "and no two menus \u2014 ever repeat.",
]

MAX_CHARS = 800
MAX_WORDS = 120


def build_pitch() -> str:
    if len(PITCH_LINES) != 4:
        raise ValueError("pitch must be exactly four lines")
    for i, line in enumerate(PITCH_LINES, start=1):
        if not line.strip():
            raise ValueError(f"line {i} must not be blank")
    # The hook (line 2) must be exactly one sentence.
    if PITCH_LINES[1].count(".") != 1:
        raise ValueError("hook must be a single sentence")
    text = "\n".join(PITCH_LINES) + "\n"
    if len(text) > MAX_CHARS:
        raise ValueError(f"pitch is {len(text)} chars, over {MAX_CHARS}")
    words = len(text.split())
    if words > MAX_WORDS:
        raise ValueError(f"pitch is {words} words, over {MAX_WORDS}")
    if not text.strip():
        raise ValueError("pitch must not be only whitespace")
    return text


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = build_pitch()
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(f"wrote {out_path} ({len(text)} chars, {len(text.split())} words)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

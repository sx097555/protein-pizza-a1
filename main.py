#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza — make.fun entry.

Writes one short pitch for the 1 kg high-protein pizza recipe to
/output/entry.txt (and prints it). The pitch names the ingredients
and amounts that carry a whole kilo of pizza to a genuinely high
protein count, and why it is worth baking in an ordinary home oven.
"""

import os
import sys

PITCH = (
    "One kilo of pizza, 130 grams of protein, zero guilt. "
    "The crust is just 200g Greek yogurt kneaded with 200g "
    "self-raising flour — no yeast, no waiting. Spread 120g "
    "tomato passata, then load it: 150g sliced grilled chicken, "
    "120g low-fat mozzarella, 100g cottage cheese, 60g turkey "
    "pepperoni and peppers. Fifteen minutes in a 220°C home oven "
    "and it comes out blistered, cheesy and properly filling. "
    "It eats like a cheat meal and fuels like a gym meal — a "
    "whole kilo you can finish and still hit your protein for "
    "the day. Bake it tonight — your macros will thank you."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(PITCH) <= 600:
        print(f"pitch is {len(PITCH)} chars, must be 1-600", file=sys.stderr)
        sys.exit(1)
    assert PITCH.strip(), "pitch must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(PITCH)
    print(PITCH)


if __name__ == "__main__":
    main()

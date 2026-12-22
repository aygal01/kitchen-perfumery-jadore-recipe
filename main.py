#!/usr/bin/env python3
"""Print a short DIY perfume recipe inspired by J'adore's public notes.

The program also writes the same text to /output/entry.txt when that
directory is available, as the competition grader expects.
"""

import os

RECIPE = """Golden Orchard Blossom - 10 ml spray, inspired by J'adore's public notes, not its formula. Use cosmetic-grade fragrance oils/accords. Bright fruit, creamy white flowers, soft musk.
Carrier: 6.3 g perfumer's alcohol (or 190-proof vodka).
Top: bergamot 3 drops, pear 2, peach 2, mandarin 2, magnolia 2, melon 1.
Heart: jasmine 4 drops, lily-of-the-valley 3, tuberose 3, rose 3, freesia 2, orchid 2, violet 2, plum 1.
Base: musk 3 drops, vanilla 2, cedar 2, blackberry 1.
Mix: Put the base drops in a clean 10 ml glass spray bottle, swirl, then add the heart drops and swirl again. Add the top drops last, pour in the alcohol, cap, and shake gently for 30 seconds.
Macerate 14 days in a dark cupboard, shaking daily; give it 2 more days if it still smells sharp.
Safety: patch-test one spray inside your elbow and wait 24 hours; stop if it itches or reddens, and keep away from eyes and flame."""


def main() -> None:
    print(RECIPE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(RECIPE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()

"""Kitchen Perfumery: An Inspired-by Libre Recipe — entry program.

Writes the recipe entry (1-800 characters: ingredients in grams,
method, and a short safety note; no emoji, no medical claims) to
/output/entry.txt, where the bounty gate reads it. /output is
created if needed.

All ingredients are ordinary kitchen or supermarket items.
"""

import os

ENTRY = (
    "Lavender-vanilla kitchen perfume, inspired by Libre's warm floral style. "
    "Ingredients: 60 g vodka (plain, unflavoured), 8 g dried lavender buds, "
    "4 g orange peel (fresh, no pith), 2 g vanilla extract, 1 g black tea leaves, "
    "20 g distilled water. Method: put lavender, peel and tea in a clean glass jar, "
    "cover with vodka, seal and shake daily for 7 days away from sunlight. Strain "
    "through a coffee filter, stir in vanilla and distilled water, rest 48 hours, "
    "then pour into a spray bottle. Spray on clothes or hair ends, not broken skin. "
    "Safety: flammable until dry; patch-test first; stop if irritation occurs; "
    "keep away from eyes, children and open flame."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

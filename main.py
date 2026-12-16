#!/usr/bin/env python3
"""Kitchen perfumery entry: one short DIY perfume recipe in grams.

The program is deliberately tiny and deterministic: it assembles the
recipe text from its parts, sanity-checks the competition gate
(1-800 characters), and writes it to entry.txt in the output folder.
No network, no randomness, no third-party packages.
"""

import os
import sys

TITLE = "Bleu Kitchen Perfume (makes about 50 g)"

# Fragrance concentrate, 10.0 g in total. The pyramid follows the
# classic blue-fragrance shape: a bright citrus-mint opening, a
# grapefruit-ginger heart, and a dry woody-incense base that stays
# on skin after the top notes fade. Every weight is a round tenth
# of a gram, so a cheap kitchen scale can measure it.
CONCENTRATE = [
    ("Top", [("lemon", 2.0), ("mint", 0.5)]),
    ("Heart", [("grapefruit", 1.7), ("ginger", 1.1)]),
    ("Base", [("cedarwood", 1.8), ("sandalwood", 1.6), ("incense", 1.3)]),
]
ALCOHOL_GRAMS = 40


def concentrate_total():
    return round(sum(w for _layer, notes in CONCENTRATE for _n, w in notes), 1)


def ingredient_line():
    layers = []
    for layer, notes in CONCENTRATE:
        weighed = ", ".join(f"{name} {weight:.1f} g" for name, weight in notes)
        layers.append(f"{layer}: {weighed}")
    return "; ".join(layers) + "."


def recipe_text():
    total = concentrate_total()
    lines = [
        TITLE,
        f"Concentrate {total:.1f} g - {ingredient_line()} "
        f"Plus {ALCOHOL_GRAMS} g perfumer's alcohol.",
        "1) On a 0.1 g scale, weigh the cedarwood, sandalwood and "
        "incense into a clean glass bottle, then ginger and grapefruit, "
        "then lemon and mint last so they don't evaporate. Swirl, cap, "
        "rest 48 hours.",
        "2) Add the alcohol, cap and shake gently. Macerate 14 days "
        "in a dark, cool cupboard, shaking daily for the first week. "
        "It opens citrusy-cool, turns warm-spicy, then dries to woods "
        "and incense.",
        "Safety: patch-test the finished diluted perfume - dab a drop "
        "inside your elbow, wait 24 hours, skip it if skin itches or "
        "reddens, and keep citrus off sun-exposed skin.",
    ]
    return "\n".join(lines) + "\n"


def output_path():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main():
    text = recipe_text()
    # Competition gate: UTF-8 text of 1 to 800 characters.
    if not 1 <= len(text) <= 800 or not text.strip():
        print(f"entry text is {len(text)} characters, outside the gate",
              file=sys.stderr)
        return 1
    if concentrate_total() != 10.0:
        print("concentrate weights do not add up to 10.0 g", file=sys.stderr)
        return 1
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())

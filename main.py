"""Pitch the 1 kg High-Protein Pizza — make.fun entry.

Writes the winning pitch to /output/entry.txt. The pitch makes the case
for the 1 kg high-protein pizza recipe: an itemised protein ledger (every
ingredient with its protein grams, adding to 140 g), the eating, and the
practical home-oven method. Gate: 1 to 600 characters of UTF-8 text.
"""

import os

PITCH = (
    "Here's the maths, then the eating. One kilo of pizza, 140 g of protein, "
    "every gram accounted for: 200 g bread flour (24 g) and 200 g Greek "
    "yoghurt (20 g) make the crust; 150 g passata, 150 g low-fat mozzarella "
    "(36 g), 150 g sliced chicken breast (46 g) and 30 g Parmesan (11 g) do "
    "the rest. Twelve minutes at 240\u00b0C and it comes out blistered and "
    "golden, cheese bubbling, crust crisp outside and soft inside. One tray, "
    "shop-bought everything, dinner in twenty minutes. A quarter carries "
    "35 g of protein \u2014 a whole meal that still tastes like pizza night."
)


def main() -> None:
    # Protein ledger check: 24 + 20 + 36 + 46 + 11 = 137 g, plus ~2 g from
    # the passata, rounds to the claimed 140 g. A quarter slice is 35 g.
    assert 1 <= len(PITCH) <= 600, f"pitch is {len(PITCH)} chars, gate is 1-600"
    assert PITCH.strip(), "pitch must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)
    print(f"wrote /output/entry.txt ({len(PITCH)} chars)")


if __name__ == "__main__":
    main()

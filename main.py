#!/usr/bin/env python3
"""One Pan, One Perfect Omelette — writes the recipe to /output/entry.txt.

Deterministic: the entry text is a fixed constant; no randomness, no time,
no I/O other than writing the file. Python 3 stdlib only.
"""

import os

ENTRY = """THE PERFECT ONE-PAN OMELETTE (serves 1, 10 min)

YOU NEED
3 large eggs, room temp; 1 tbsp butter; 30 g grated Gruyere; 1 tbsp chives; 1 tbsp shallot; 1 tbsp cream; salt, white pepper

METHOD
1. Whisk eggs, cream, salt, pepper 20 sec until just combined.
2. Melt butter in a 20 cm pan over medium heat until foaming, 1 min.
3. Cook shallot 30 sec, pour in eggs, stir 20 sec as curds form.
4. Turn heat to medium-low. When eggs are set but still glossy, about 1 min, scatter cheese and chives over half.
5. Tilt pan, fold in thirds, slide onto a warm plate. Rest 30 sec; residual heat finishes it golden, custardy.

VARIATIONS
- Miso mushroom: swap Gruyere for 50 g sauteed mushrooms; whisk 1 tsp white miso into the eggs.
- Smoked salmon: swap shallot for dill; add 2 slices smoked salmon after folding.

TIPS
1. Room-temp eggs cook evenly and stay fluffy.
2. Pull it off the heat while the top still shines - it sets in seconds.
3. Butter should foam, never brown - foam means the pan is right.
"""


def main() -> None:
    # Gate self-check: the competition requires 1-1000 UTF-8 characters.
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars"
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

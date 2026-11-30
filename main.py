"""One-Kilogram High-Protein Donuts — make.fun entry.

Writes a single complete donut recipe for 1 kg of high-protein flour
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Python 3.13, stdlib only, no network, deterministic.
"""

import os
import sys

RECIPE = """High-Protein Donuts — 1 kg Flour, Pillowy and Golden (Makes ~32)

Mix: 1000 g bread flour, 500 g milk (38°C), 2 eggs (~100 g), 120 g sugar, 80 g butter, 11 g instant yeast, 15 g salt.

1. Mix milk, yeast and sugar. Add flour, eggs, salt; knead 10 min until smooth (windowpane).
2. Rest 15 min, then rise 60-75 min at 27°C until doubled.
3. Divide into 55 g pieces, roll into balls, rest 10 min, shape rings.
4. Proof 35-45 min until puffy; poke — the dent springs back slowly.
5. Fry 170-175°C, 60-75 sec per side, until deep golden. Drain on a wire rack 2 min.

Toppings: (A) Vanilla glaze: 120 g icing sugar, 2 tbsp milk, ½ tsp vanilla — whisk and dip while warm. (B) Cinnamon sugar: 100 g sugar + 1 tsp cinnamon — toss warm donuts in it.

Tips: (1) Thermometer: hold oil at 170-175°C — cooler soaks in, hotter leaves raw centres. (2) Proof by the poke test — under-proofed stays dense, over-proofed collapses. (3) Cool on a rack, not paper towels — steam makes them soggy; glaze warm."""


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE
    assert 1 <= len(text) <= 1000, f"recipe length {len(text)} out of range 1-1000"
    assert text.strip(), "recipe must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"entry.txt: {len(text)} characters — OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())

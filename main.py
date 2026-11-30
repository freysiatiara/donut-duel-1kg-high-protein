#!/usr/bin/env python3
"""Donut Duel entry: writes one complete 1 kg high-protein donut recipe.

The recipe is a single fixed text, written exactly as it stands to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when the grader sets
it). Stdlib only. Deterministic: no network, no clock, no randomness.
"""

import os

RECIPE = """1 KG HIGH-PROTEIN DONUTS (30)

DOUGH: 1 kg high-protein flour, 560 ml warm milk (37C), 100 g sugar, 11 g instant yeast, 15 g salt, 80 g soft butter, 2 large eggs.

1. Stir yeast and 1 tbsp sugar into the milk; rest 5 min till foamy.
2. Mix flour, sugar, salt; add eggs and yeast milk. Knead 10-12 min till smooth, stretchy (windowpane test).
3. Knead in butter 5 min more, till glossy.
4. Cover; rise 60-90 min warm till doubled.
5. Roll 1.5 cm thick; cut 8 cm rings, 3 cm hole. Rest 30 min till puffy.
6. Fry at 175C, 60-90 sec a side, till golden. Drain on a rack.

TOPPINGS: (a) Sugar glaze: whisk 150 g icing sugar, 3 tbsp milk, 1 tsp vanilla; dip warm donuts. (b) Cinnamon sugar: toss donuts in 100 g sugar + 2 tsp cinnamon.

TIPS: 1. Keep oil at 175C: cooler oil makes greasy donuts; hotter oil browns them raw inside. 2. Proof fully: poked dough should spring back slowly, or donuts stay dense. 3. Fry 3-4 at a time; drain on a rack, not paper, so they stay crisp, soft inside.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)
    # Guard: the graded file must be exactly the recipe, nothing more.
    with open(path, "r", encoding="utf-8", newline="\n") as f:
        written = f.read()
    assert written == RECIPE, "entry.txt differs from RECIPE"
    assert len(written) == 985, "entry.txt must be exactly 985 chars"


if __name__ == "__main__":
    main()

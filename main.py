"""Fridge Raid Breakfast entry: writes the recipe to entry.txt.

Deterministic, no network. Output goes to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

# Protein: 2 eggs ~12 g + cheddar ~7 g + yogurt ~10 g + bread ~4 g.
RECIPE = """THE GOLDEN FRIDGE-RAID SCRAMBLE
One pan, ten minutes, about 33 g protein. Serves 1.

Ingredients
- 2 large eggs
- 1 slice bread
- 30 g mature cheddar, grated
- 40 g frozen spinach (a small handful)
- 100 g Greek yogurt
- 1 tsp butter or oil
- Salt, black pepper and a pinch of chilli flakes

Method
1. Put the bread in the toaster. Tip the spinach into a mug, cover with boiling water from the kettle, leave 1 minute, then squeeze dry.
2. Beat the eggs with a pinch of salt and pepper.
3. Melt the butter in a pan over medium heat, add the spinach and cook for 1 minute.
4. Pour in the eggs, stir slowly with a wooden spoon, and take the pan off the heat when the eggs are just set and glossy.
5. Stir in the cheddar until it melts through the eggs.
6. Pile the scramble onto the toast, scatter over the chilli flakes, and eat with the yogurt on the side.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)
    print(RECIPE)
    print("chars:", len(RECIPE))


if __name__ == "__main__":
    main()

"""Write one complete fried rice recipe to entry.txt.

Stdlib only, deterministic: the same bytes every run.
"""

import os

RECIPE = (
    # 987 chars: sauce + protein + veg + egg + aromatics with exact
    # amounts; steps with times and heat; 2 variations; 3 tips that keep
    # grains separate, smoky and never soggy. The upgrade idea is wok hei
    # plus sauce poured round the edges, never on top.
    "SMOKY GARLIC-CHILLI CHICKEN FRIED RICE (serves 2)\n"
    "Sauce: 2 tbsp soy, 1 tbsp oyster, 1 tsp dark soy, 1 tsp sesame oil, "
    "1/2 tsp sugar, pinch white pepper.\n"
    "Rice: 3 cups cold day-old jasmine rice. Protein: 200g chicken thigh, "
    "diced. Veg: 1/2 cup peas, 2 spring onions. Egg: 2 eggs, beaten. "
    "Aromatics: 3 garlic cloves, 1 tsp ginger, 1 red chilli.\n"
    "Method: Heat wok on highest heat 2 min till smoking. Add 1 tbsp oil, "
    "sear chicken 3 min, remove. Scramble eggs 30 sec, remove. Fry garlic, "
    "ginger, chilli 20 sec. Add rice, press flat, fry undisturbed 2 min for "
    "wok hei, toss 2 min. Pour sauce round the edges, toss 1 min. Return "
    "chicken, egg, peas, toss 1 min. Off heat, stir in spring onions.\n"
    "Variations: (1) Prawns for chicken, plus 1 tsp fish sauce. "
    "(2) Veggie: smoked tofu and mushrooms, extra chilli.\n"
    "Tips: (1) Day-old fridge-cold rice fries, never steams. "
    "(2) Smoking-hot wok, dry pan: grains stay separate and smoky. "
    "(3) Sauce round the edges, never on top, so rice stays dry, never soggy."
)


def main() -> None:
    # Gate: 1-1000 chars, not only whitespace.
    assert 1 <= len(RECIPE) <= 1000, "recipe out of range"
    assert RECIPE.strip(), "recipe is blank"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()

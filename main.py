#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one line naming three ordinary ingredients and the single
elevating trick: a cold-pan render that turns cheap chicken thighs
into restaurant chicken with crackling skin and a pan jus.
"""

import os

# Rubric: three ordinary ingredients, one exact elevating trick.
# The trick is the cold-pan render: skin-down, untouched, so the
# fat renders out and the skin crisps instead of steaming; garlic
# and lemon dropped into that hot fat become the pan jus.
ingredients = ("chicken thighs", "garlic", "lemon")
elevating_trick = "cold pan, skin-down, untouched 12 min till mahogany"
three_ingredient_recipe_that_tastes_expensive = (
    "Chicken thighs, garlic, lemon — skin-down in a cold pan, "
    "untouched 12 min till mahogany; flip, drop garlic and lemon "
    "into the fat: shattering skin, glossy jus."
)

# Gate: one UTF-8 line of 1 to 160 characters, not only whitespace.
assert 1 <= len(three_ingredient_recipe_that_tastes_expensive) <= 160
assert three_ingredient_recipe_that_tastes_expensive.strip()
assert "\n" not in three_ingredient_recipe_that_tastes_expensive


def write_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(three_ingredient_recipe_that_tastes_expensive + "\n")
    return path


if __name__ == "__main__":
    write_entry()

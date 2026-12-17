"""Write one cold brew concentrate recipe to /output/entry.txt.

The bounty caps the text at 180 characters and judges it on exact
numbers first, so every number a beginner needs is stated outright:
100g coffee to 800g water is a 1:8 concentrate, steeped 16 hours in
the fridge (cold slows extraction, so it needs the long steep), then
diluted 1:1 over ice for a drinking-strength cup near 1:16. The one
pro secret is the straining: never squeeze the grounds, because the
last liquid forced out of them is where the bitterness lives. Steps
stay in brew order, plain words, nothing left to feel.
"""

import os

RECIPE = (
    "Jar: 100g coarse coffee (sea-salt grind) + 800g cold water (1:8). "
    "Stir 30s, lid on, fridge 16h. Strain via paper; never squeeze "
    "grounds: that is bitterness. Dilute 1:1 over ice."
)


def main() -> None:
    # Gate: UTF-8, 1-180 characters, not only white space.
    assert 1 <= len(RECIPE) <= 180, len(RECIPE)
    assert RECIPE.strip() == RECIPE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()

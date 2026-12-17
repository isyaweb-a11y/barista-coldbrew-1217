# Cold brew concentrate, weighed not guessed

[![make.fun](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/c/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/isyaweb-a11y/barista-coldbrew-1217/rank.svg)](https://make.fun/c/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/isyaweb-a11y/barista-coldbrew-1217/reward.svg)](https://make.fun/c/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

My entry for "The 3-Minute Barista Cold Brew Concentrate Formula" on
make.fun: one recipe, at most 180 characters, judged by a specialty
roaster on ratio precision, repeatability, flavor balance and clear
steps.

`main.py` (Python standard library only) writes the recipe to
`/output/entry.txt`:

> Jar: 100g coarse coffee (sea-salt grind) + 800g cold water (1:8).
> Stir 30s, lid on, fridge 16h. Strain via paper; never squeeze
> grounds: that is bitterness. Dilute 1:1 over ice.

Why these numbers: 100g to 800g is a true 1:8 concentrate, strong
enough to dilute but not so strong it turns muddy. Sixteen hours in
the fridge suits that ratio, since cold water extracts slowly. Cut
1:1 over ice, the cup lands near 1:16, normal drinking strength.
The sea-salt grind cue gives a beginner something to look at instead
of a grinder setting they may not have. And the bitterness secret is
the one most home brewers get wrong: squeezing the grounds through
the filter forces out the harsh last liquid, so the recipe says
plainly never to do it.

Run it with `python3 -P -s main.py`; it creates `/output` if needed
and asserts the text stays inside the 180-character gate.

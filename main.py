#!/usr/bin/env python3
"""Kitchen Perfumery: an inspired-by Black Opium recipe.

Prints a small-batch, kitchen-ingredient fragrance recipe that echoes
Black Opium's signature contrast -- bitter coffee against sweet vanilla,
lifted by white flowers and darkened with licorice. This is an original
home recipe inspired by that mood; it is not affiliated with, endorsed
by, or a copy of any commercial perfume formula.

Standard library only. Deterministic: no input, no randomness, no network.
"""

RECIPE = """\
KITCHEN PERFUMERY -- "MIDNIGHT COFFEE BLOOM"
An inspired-by Black Opium recipe from ordinary kitchen ingredients.
(Original home recipe, inspired by the coffee-vanilla-white-flower mood;
not affiliated with or a copy of any commercial fragrance.)

THE IDEA, NOTE BY NOTE
  Coffee (top/heart)   : dark-roast coffee beans -- the bitter sparkle
  White flowers (heart): jasmine tea + orange-blossom water -- the glow
  Vanilla (base)       : vanilla extract or a split vanilla pod -- warmth
  Licorice (base)      : licorice root or star anise -- the dark twist
  Cocoa + brown sugar  : a pinch each, for the gourmand shadow

MAKES: about 30 ml of eau de toilette strength scent

YOU NEED
  - 25 ml high-proof neutral vodka (as strong as you can buy)
  - 1 tbsp coarsely cracked dark-roast coffee beans
  - 1 tsp loose jasmine tea (or 1 jasmine tea bag, opened)
  - 1 tsp vanilla extract (or 1/2 vanilla pod, split and scraped)
  - 1 small piece of licorice root, or 1/2 star anise pod, crushed
  - 1/2 tsp cocoa powder (unsweetened)
  - 1/2 tsp brown sugar
  - 1 tsp orange-blossom water (optional, for the white-flower lift)
  - 1 tsp vegetable glycerin (optional; helps the scent linger)
  - A clean 50 ml glass jar with a tight lid, a coffee filter, a funnel,
    and a small dark spray bottle

METHOD
  1. Build the base. Put the coffee, jasmine tea, licorice (or anise),
     cocoa, and brown sugar in the jar. Pour the vodka over everything.
     Add the vanilla extract (or the split pod and its seeds).
  2. Macerate. Seal the jar and keep it in a dark cupboard for 7-14 days,
     shaking it once a day. The liquid will turn deep amber-brown; the
     coffee should smell rich, not burnt, and the vanilla should round
     off the edges.
  3. Strain. Pour through a coffee filter into a clean jug; repeat until
     no sediment remains. Squeeze the filter gently -- that last liquid
     is the most concentrated.
  4. Finish. Stir in the orange-blossom water and glycerin, if using.
     Rest the strained scent, sealed and dark, for another 3-7 days so
     the notes marry; it gets noticeably smoother.
  5. Bottle. Funnel into the dark spray bottle. Label it with the name
     and the date you made it.

HOW IT WEARS
  First spray: a shot of sweetened espresso. After 15 minutes the jasmine
  and orange blossom open up, bright against the coffee. The dry-down is
  vanilla, cocoa, and a whisper of licorice -- cozy and a little sultry,
  lasting roughly 3-5 hours on skin, longer on fabric.

TUNE IT TO TASTE
  - More coffee bite : add 1 tsp extra beans, or macerate 3 days longer.
  - More floral      : double the jasmine tea; add the orange-blossom
                       water at bottling, never before maceration.
  - Sweeter/darker   : add 1/2 tsp more vanilla and a pinch more sugar.
  - Less licorice    : use half the root, or swap in a pinch of fennel
                       seed for a softer anise note.

SAFETY -- READ BEFORE YOU SPRAY
  - This is a fragrance for external use only. Do NOT drink it, however
    much it smells like dessert.
  - Patch-test on your inner wrist first and wait 24 hours; kitchen
    ingredients can still irritate skin, especially with sun exposure.
  - Vodka-based scent is flammable: keep away from flames and heat.
  - Keep out of reach of children and pets. Avoid eyes and broken skin.
  - Coffee and cocoa can stain light fabric -- spray skin, not silk.
  - Use within about 6 months; if it smells sour or sharp, discard it.
"""


TROUBLESHOOTING = """\
TROUBLESHOOTING
  - Smells like plain vodka : it is under-macerated. Reseal for a week,
    shaking daily; coffee and vanilla need time to dissolve into alcohol.
  - Too bitter or ashy      : the beans were ground too fine or roasted
    too dark. Strain now, add 1/2 tsp vanilla, and rest 3 more days.
  - Cloudy after bottling   : fine cocoa or sugar sediment. Let it settle
    overnight in the fridge, then decant or re-filter through paper.
  - Fades within an hour    : add the glycerin, spray on moisturized
    skin, and keep the bottle dark -- light breaks down coffee notes.
  - Licorice shouts         : dilute with 5 ml plain vodka plus 1/2 tsp
    vanilla extract; the anise edge softens as it rests.
"""

# Base batch is ~30 ml. Each row: (ingredient, amount for 30 ml, unit).
# Scaling is linear; maceration time does not change with batch size.
BASE_BATCH_ML = 30
INGREDIENTS = [
    ("high-proof vodka", 25.0, "ml"),
    ("cracked coffee beans", 1.0, "tbsp"),
    ("jasmine tea", 1.0, "tsp"),
    ("vanilla extract", 1.0, "tsp"),
    ("cocoa powder", 0.5, "tsp"),
    ("brown sugar", 0.5, "tsp"),
    ("orange-blossom water", 1.0, "tsp"),
    ("vegetable glycerin", 1.0, "tsp"),
]


def scaling_table(targets_ml=(15, 30, 60)) -> str:
    """Render ingredient amounts for a few batch sizes, scaled linearly."""
    header = "BATCH SCALING (maceration time stays 7-14 days at any size)"
    columns = "  " + f"{'ingredient':<24}" + "".join(
        f"{str(t) + ' ml':>12}" for t in targets_ml
    )
    rows = [header, columns]
    for name, amount, unit in INGREDIENTS:
        cells = "".join(
            f"{amount * t / BASE_BATCH_ML:>9.2f} {unit:<2}" for t in targets_ml
        )
        rows.append(f"  {name:<24}{cells}")
    rows.append("  licorice root / star anise: 1 small piece per 30 ml,")
    rows.append("  scaled by eye -- a little goes a long way.")
    return "\n".join(rows)


def main() -> None:
    print(RECIPE)
    print(scaling_table())
    print()
    print(TROUBLESHOOTING)


if __name__ == "__main__":
    main()

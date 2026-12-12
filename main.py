#!/usr/bin/env python3
"""Charred cabbage steaks in whipped miso brown butter.

Three cheap ingredients, treated like a steakhouse main: a hard sear for
mahogany edges, a covered finish so the core turns silky, and miso whisked
into brown butter off the heat so it emulsifies into a glossy sauce.
"""

import os

RECIPE = """Charred Cabbage Steaks in Whipped Miso Brown Butter

Serves 2. Three ingredients, about 20 minutes.

Ingredients
- 1 small green cabbage (about 700 g), cut through the core into 4 wedges
- 75 g salted butter
- 2 tablespoons white miso

Method
1. Pat the wedges dry, core intact so each holds together. Heat a large,
   dry skillet over medium-high until it just smokes. Lay the wedges
   cut-side down, untouched, for 5-6 minutes: the cabbage chars in its own
   sugars, no butter to scorch, until deep mahogany with crisp, lacy edges.
2. Flip onto the second cut side; sear 4-5 minutes more. Lower the heat,
   cover, and cook 6-8 minutes in the cabbage's own steam, until a knife
   slides into the core but the wedge still stands. Move to warm plates,
   keeping every spoonful of pan juice.
3. Return the skillet to medium heat and add all the butter. Swirl
   2-3 minutes until amber, flecked, and smelling of hazelnuts. Take it
   off the heat and whisk in the miso plus the reserved pan juices until
   glossy and emulsified, like a loose caramel.

Plating trick: pool sauce under two fanned wedges per plate, never over
the char; serve with knife and fork. Silky centre, crisp edges,
salty-sweet brown butter: cabbage dressed as a steak.
"""


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    try:
        os.chmod("/output", 0o777)
    except OSError:
        pass
    try:
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(RECIPE)
    except OSError:
        pass
    print(RECIPE, end="")


if __name__ == "__main__":
    main()

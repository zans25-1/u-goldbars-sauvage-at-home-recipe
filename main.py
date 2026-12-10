#!/usr/bin/env python3
"""Entry for make.fun bounty "Sauvage at Home: One DIY Recipe".

Writes one short DIY recipe that recreates the Dior Sauvage scent at home
from its public notes to /output/entry.txt. Deterministic: the same bytes
on every run. The recipe is an original inspired-by formula, not the
commercial one.
"""

import os

RECIPE = (
    "SAUVAGE AT HOME - inspired-by Eau de Parfum, ~17% (makes 60 ml)\n"
    "\n"
    "CONCENTRATE (10 ml, in a 15 ml amber bottle):\n"
    "TOP: bergamot EO 2.4 ml. HEART: lavender EO 2.0 ml, Sichuan pepper EO\n"
    "0.8 ml, star anise EO 0.6 ml. BASE: ambroxan 10% 1.2 ml, vanilla\n"
    "absolute 10% 0.8 ml. Top up with DPG (dipropylene glycol) 2.2 ml\n"
    "to 10.0 ml. Expect a fresh spicy opening drying down to a warm,\n"
    "amber-woody base.\n"
    "\n"
    "METHOD\n"
    "1. Add base first, then heart, then top, swirling after each.\n"
    "2. Macerate the concentrate 14 days, cool and dark, shaking daily.\n"
    "3. Dilute: 10 ml concentrate + 50 ml perfumer's alcohol 96% = 60 ml\n"
    "at ~17% (EDP strength).\n"
    "4. Rest 4 weeks, shake daily in week 1, then chill 24 h in the\n"
    "fridge and filter through a coffee filter.\n"
    "\n"
    "SAFETY: Patch-test 24 h on the inner arm before wearing. Alcohol is\n"
    "flammable - no flame, mix with ventilation. Keep off eyes; bergamot\n"
    "is phototoxic, so no sun on sprayed skin. Store cool, dark, sealed,\n"
    "out of children's reach."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)
    print(RECIPE)
    print("---")
    print("chars:", len(RECIPE))


if __name__ == "__main__":
    main()

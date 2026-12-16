#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the 2 AM three-ingredient snack recipe to entry.txt."""

import os
import stat
from pathlib import Path

RECIPE = """Fridge-Light Cheese-Rice Crisp, 9 min, 1 pan

Exactly 3 ingredients:
1. 180 g cold leftover cooked rice
2. 1 egg (50 g), beaten
3. 60 g shredded sharp cheddar

1. Stir rice, egg, and 40 g cheddar in a bowl for 30 seconds, until every grain is coated.
2. Press into a 16 cm disc, 1 cm thick, in a dry nonstick pan on medium heat. Scatter the last 20 g cheddar on top.
3. Cook 4 minutes, untouched: the cheddar fries in its own fat into a lacy crust holding the rice together.
4. Flip once, cook 3 minutes more, fold like a taco, eat hot — shattering edges, steamy rice inside, one pan to wash.
"""


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main() -> None:
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(RECIPE, encoding="utf-8")
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()

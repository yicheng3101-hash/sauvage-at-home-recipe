#!/usr/bin/env python3
"""Sauvage at Home: one DIY recipe.

Writes the recipe to $MAKEFUN_OUTPUT_DIR/entry.txt (stdlib only,
deterministic: same bytes on every run).
"""

import os
import stat

ENTRY = """Sauvage at Home: 10 ml EDP, 20%. Inspired-by, not Dior's formula.
CONCENTRATE 2.00 g: top: Calabrian bergamot FCF 0.60 g (30%); heart: lavender 0.42 g (21%), Sichuan pepper 0.12 g (6%), star anise 0.02 g (1%); base: ambroxan 0.60 g (30%), vanilla 0.24 g (12%).
1. Warm bath (35-40 C, no flame): dissolve ambroxan + vanilla in 1 g alcohol until clear.
2. Add heart, bergamot last; swirl. Rest 7 days dark, shake daily.
3. Add 8.00 g perfumer's alcohol (96%) for 10 ml at 20%. Macerate 21 days dark; shake daily week 1, then weekly. Chill 24 h, filter if cloudy, bottle, label, rest 48 h.
CHECK: day 7 pepper tingles, not bites; day 21 bergamot softened, dry-down 6-8 h. TUNE: too sharp, rest 7 more days; too sweet, cut vanilla 0.05 g; pepper bites, add lavender 0.05 g.
SAFETY: patch-test inner elbow 24 h, stop if red. FCF bergamot only. Alcohol flammable: ventilate, no flame/heat, gloves, never ingest, avoid eyes/broken skin. Store upright, cool, dark, from children; use in 12 months.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print("wrote %s (%d chars)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()

---
title: Proportional Healing
for_techniques: true
---

`prop_healing x, y` Heal x an amount equal to (y \* the user's maximum HP). <a href="Healing_Herb" class="wikilink" title="Healing Herb">Healing Herb</a> heals the user's team for 33% of the user's max HP.

## In the game's code

Applies the "prop_healing" effect to a technique.

This effect restores HP to one or more monsters based on a percentage
of the user's maximum HP. It allows healing to scale with the user's
durability rather than being a fixed value.

**Parameters**

- `objectives`: Colon-separated string specifying which monsters are
  healed. Examples:
    - `own_monster` → heals only the user.
    - `enemy_monster` → heals only the target.
    - `enemy_monster:own_monster` → heals both the user and the target.
- `proportional`: Float value between 0 and 1 representing the fraction
  of the user's maximum HP to restore (e.g., `0.25` for 25%).

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/prop_healing.py` (GPL-3.0).*

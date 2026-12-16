---
title: Proportional Damage
---

`prop_damage x, y` Do damage to x, an amount equal to (y \* the target's maximum HP). <a href="Panjandrum" class="wikilink" title="Panjandrum">Panjandrum</a> deals 25% of the target’s max HP. <a href="Tooth_for_Tooth" class="wikilink" title="Tooth for Tooth">Tooth for Tooth</a> does proportional damage to both user and target.

*From [Techniques](../../pages/techniques/#Effects).*

## In the game's code

Applies the "prop_damage" effect to a technique.

This effect deals proportional damage to one or more monsters based on
a percentage of the target's maximum HP. It allows damage to scale with
the target's durability rather than being a fixed value.

**Parameters**

- `objectives`: Colon-separated string specifying which monsters are
  affected. Examples:
    - `enemy_monster` → damages only the enemy.
    - `enemy_monster:own_monster` → damages both the enemy and the user.
- `proportional`: Float value between 0 and 1 representing the fraction
  of the target's maximum HP to use as damage (e.g., `0.25` for 25%).

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/prop_damage.py` (GPL-3.0).*

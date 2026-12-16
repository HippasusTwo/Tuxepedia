---
title: Cooldown Modifier
---

`cooldown x` Increases or decreases the recharge time for x's techniques (with x being own monster, enemy monster or both). Can indicate which types of technique are \*not\* affected, so for example <a href="Pouch" class="wikilink" title="Pouch">Pouch</a> reduces the user's recharge time for non-damaging techniques. Currently <a href="Pouch" class="wikilink" title="Pouch">Pouch</a> is unique in using this effect.

*From [Techniques](../../pages/techniques/#Effects).*

## In the game's code

Applies a cooldown to a monster's techniques, delaying their availability
within a specified recharge range.

**Parameters**

- `objectives`: The targets affected (e.g. `own_monster`, `enemy_monster`,
  or a combination like `enemy_monster:own_monster`).
- `current_cooldown`: The number of turns to delay before the technique can be used
  again. Must be within `RECHARGE_RANGE`.
- `parameter`: The technique attribute to check (e.g. `category`, `range`, etc.).
- `value`: The expected attribute value (e.g. `animal` for category).

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/cooldown_modifier.py` (GPL-3.0).*

---
title: Cooldown Modifier
for_techniques: true
---

`cooldown_modifier x, y, z, w` Increases the recharge time for x's techniques (with x being own monster, enemy monster or both) by y turns, or decreases it by one turn if y is 0. Can indicate which types of technique are \*not\* affected (those whose z is w; w can list several, separated by colons), so for example <a href="Pouch" class="wikilink" title="Pouch">Pouch</a> reduces the user's recharge time for non-damaging techniques. <a href="Counterspell" class="wikilink" title="Counterspell">Counterspell</a>, <a href="Magic_Spell" class="wikilink" title="Magic Spell">Magic Spell</a> and <a href="Sockpuppet" class="wikilink" title="Sockpuppet">Sockpuppet</a> use this effect too.

## In the game's code

Applies a cooldown to a monster's techniques, delaying their availability
within a specified recharge range.

**Parameters**

- `objectives`: The targets affected (e.g. `own_monster`, `enemy_monster`,
  or a combination like `enemy_monster:own_monster`).
- `current_cooldown`: The number of turns to delay before the technique can be used
  again. Must be within `RECHARGE_RANGE`.
- `parameter`: The technique attribute to check (e.g. `category`, `range`, etc.).
- `value`: The attribute value, or several separated by `:` (e.g.
  `ranged:special` for range). Techniques with one of these values are
  left alone and all the others are affected. With `types` as the
  parameter it is the other way round: only techniques of that type are
  affected.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/cooldown_modifier.py` (GPL-3.0).*

---
title: Give
for_techniques: true
---

## In the game's code

Gives a status to a monster.

This effect attempts to apply a status condition to one or more target
monsters. The chance of success depends on the technique's potency and
accuracy compared against random rolls. Targets may resist the effect if
immune due to items.

**Parameters**

- `condition`: The status slug to apply (e.g. `enraged`).
- `objectives`: Colon-separated list of target groups (e.g.
  `enemy_monster` or `enemy_monster:own_monster`).

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/give.py` (GPL-3.0).*

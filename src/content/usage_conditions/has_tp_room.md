---
title: Has TP Room
---

## In the game's code

Checks whether a monster can still gain training points (TP) for a stat.

The check passes only when the monster is below *both* training limits
defined in the monster rules: the per-stat cap (`max_tps`) for the given
statistic *and* the overall cap (`max_total_tps`) across all stats. If
either cap is already reached, the condition fails, which makes TP-granting
items (e.g. the `raise_*` items) ineligible for use on that monster.

**Parameters**

- `statistic`: The statistic to check (e.g. `hp`, `armour`, `speed`).

**Returns**

- `True` if the stat is below its per-stat cap and the total is below the
  overall cap.
- `False` otherwise.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/conditions/has_tp_room.py` (GPL-3.0).*

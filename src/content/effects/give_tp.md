---
title: Give TP
---

## In the game's code

Permanently grants a target training points (TP) for a given statistic.

Unlike `change_stat` (which writes an unbounded custom stat boost), this
effect routes through :meth:`Monster.give_tps`, so the grant respects the
monster's natural training limits (per-stat and total TP caps defined in
the monster rules). Once a cap is reached, further grants add nothing.

**Parameters**

- `statistic`: The type of statistic to train (e.g. `hp`, `armour`,
  `speed`).
- `amount`: The number of training points to grant.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/give_tp.py` (GPL-3.0).*

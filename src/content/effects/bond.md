---
title: Bond
---

## In the game's code

Changes the target monster's bond by a fixed amount.

Unlike `food_preference`, the change ignores the monster's tastes, so
every monster gains (or loses) the same amount. An int is an absolute
change, a float is a fraction of the monster's current bond. Decreases stop
at the bond floor of the monster's evolution stage, and the effect fails if
the bond couldn't move at all (for instance a gain on a monster that already
adores its trainer).

**Parameters**

- `amount`: Bond to add, negative to remove.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/bond.py` (GPL-3.0).*

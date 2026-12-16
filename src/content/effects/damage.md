---
title: Damage
for_techniques: true
---

## In the game's code

Applies damage to one or more target monsters.

This effect is triggered when `damage` is defined in a technique's
effect list. It calculates damage based on the technique, user, and
target, then reduces the target's HP accordingly.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/damage.py` (GPL-3.0).*

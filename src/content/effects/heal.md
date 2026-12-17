---
title: Heal
contributors:
- Sanglorian
wiki_title: Heal
for_techniques: true
---

Restore X hit points.

`heal x, y` Heal x by y damage, if y is a number (say, 20 or 50). If y is a fraction, heal x by (y \* target's maximum HP). *(No such examples yet, except among items.)*

## In the game's code

Applies the "heal" effect to a monster.

This effect restores the target's HP by either a fixed amount or a
percentage of its maximum HP, depending on the specified heal type.
Healing may be blocked if the monster is affected by the "festering"
status and the item used is a potion.

**Parameters**

- `amount`: Integer or float value.
    - If integer: constant HP to heal.
    - If float: percentage of total HP to heal (e.g. `0.5` for 50%).
- `heal_type`: Indicates whether the amount is `fixed` or
  `percentage`.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/heal.py` (GPL-3.0).*

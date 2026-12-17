---
title: Die
---

## In the game's code

Applies one random status from a predefined list to the target monster.

This effect is typically triggered by held items such as `Die`, which
grant a random condition (e.g. `enraged` or `sniping`) when combat begins.

**Parameters**

- `statuses`: A colon-separated string of status slugs
  (e.g. `"enraged:sniping"`).

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/die.py` (GPL-3.0).*

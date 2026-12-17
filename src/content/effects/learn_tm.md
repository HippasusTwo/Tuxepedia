---
title: Learn TM
---

## In the game's code

Applies the "learn_tm" effect to a monster.

This effect teaches the target a specific technique defined by its slug.
It is typically used when an item (such as a TM or scroll) allows a
monster to learn a fixed move.

**Parameters**

- `technique`: The slug identifier of the technique to be taught
  (e.g., `ram`, `ice_beam`).

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/learn_tm.py` (GPL-3.0).*

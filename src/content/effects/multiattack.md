---
title: Multiattack
---

`multiattack x` Make a number of attacks equal to x. For example, <a href="Leaf_Barrage" class="wikilink" title="Leaf Barrage">Leaf Barrage</a> attempts two hits.

*From [Techniques](../../pages/techniques/#Effects).*

## In the game's code

Applies the "multiattack" effect to a technique.

This effect allows a technique to be executed multiple times in the
same turn, up to the specified number of repetitions. Each successful
hit enqueues another attack action until the maximum count is reached.

**Parameters**

- `times`: Integer value indicating how many times the technique
  can be repeated in a single turn.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/multiattack.py` (GPL-3.0).*

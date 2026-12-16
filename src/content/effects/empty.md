---
title: Empty
---

`empty` The technique does nothing, by design. <a href="Wiggle" class="wikilink" title="Wiggle">Wiggle</a> is the only example so far.

*From [Techniques](../../pages/techniques/#Effects).*

## In the game's code

Applies the "empty" effect to a technique.

This effect allows a technique to display its animation without failing,
even if the effect list is empty. Normally, a technique with no effects
would automatically fail because success defaults to `False`.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/empty.py` (GPL-3.0).*

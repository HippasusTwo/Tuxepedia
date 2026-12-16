---
title: Appear
---

`disappear x` The user disappears for a turn (not able to be targeted by attacks), and then returns to use technique "x". For example, <a href="Oven" class="wikilink" title="Oven">Oven</a> causes the user to disappear for a turn and then use <a href="Fire_Ball" class="wikilink" title="Fire Ball">Fire Ball</a> on their return. <a href="Burrow_Blast" class="wikilink" title="Burrow Blast">Burrow Blast</a> does the same but with <a href="Strike" class="wikilink" title="Strike">Strike</a>. `appear` is the matching effect that ends the disappear effect.

*From [Techniques](../../pages/techniques/#Effects).*

## In the game's code

Makes a Tuxemon re-appear after it has previously disappeared.

This effect resets the monster's `out_of_range` state and publishes a
`monster_appeared` event. It typically follows the `disappear` effect.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/appear.py` (GPL-3.0).*

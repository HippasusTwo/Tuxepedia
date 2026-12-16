---
title: Move Type
for_techniques: true
---

`move_type x` The element of the move changes to match the element of x, which is either the user or the target. <a href="External_Power" class="wikilink" title="External Power">External Power</a> and <a href="Inner_Power" class="wikilink" title="Inner Power">Inner Power</a> take the user's element; <a href="Power_Theft" class="wikilink" title="Power Theft">Power Theft</a> takes the target's.

## In the game's code

Applies the "move_type" effect to a technique.

This effect changes the type of a move to match the type of either the
user or the target monster. For example, if a Fire-type monster uses a
move with this effect, the move becomes a Fire-type attack, benefiting
from same-type attack bonus (STAB).

**Parameters**

- `direction`: Determines whose type the move will adopt.
    - `own_monster`: The move takes on the type(s) of the user monster.
    - `enemy_monster`: The move takes on the type(s) of the target monster.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/move_type.py` (GPL-3.0).*

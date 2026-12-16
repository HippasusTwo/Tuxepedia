---
title: Move Type
---

`move_type x` The element of the move changes to match the element of x, which is either the user or the target. *(No such examples yet.)*

*From [Techniques](../../pages/techniques/#Effects).*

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

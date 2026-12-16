---
title: Reverse
---

`reverse x` Change x's element back to its original element after it has been switched. X can be the player's monster, the opponent's monster, both, etc. <a href="Neutralize" class="wikilink" title="Neutralize">Neutralize</a> reverses type changes for every creature on the field, if they have been `switch`ed, and is currently the only technique to use the reverse effect.

*From [Techniques](../../pages/techniques/#Effects).*

## In the game's code

Applies the "reverse" effect to a technique.

This effect resets the type(s) of one or more monsters back to their
original default values. It is typically used to undo type-changing
effects applied earlier in battle.

**Parameters**

- `objectives`: Colon-separated string specifying which monsters are affected. Examples:
    - `enemy_monster` → resets only the enemy's type(s).
    - `own_monster` → resets only the user's type(s).
    - `enemy_monster:own_monster` → resets both the enemy's and the user's type(s).

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/reverse.py` (GPL-3.0).*

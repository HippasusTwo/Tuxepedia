---
title: Switch
---

`switch x, y` Changes x's element to y, which can be a specific element or random. X can be the player's monster, the opponent's monster, both, etc. For example, <a href="Ants" class="wikilink" title="Ants">Ants</a> changes the opponent's element to Earth while <a href="Chameleon" class="wikilink" title="Chameleon">Chameleon</a> changes the user's element to Wood. If a monster has two elements, both are replaced by the new element.

*From [Techniques](../../pages/techniques/#Effects).*

## In the game's code

Applies the "switch" effect to a technique.

This effect changes the elemental type(s) of one or more target monsters.
It can assign a specific element or select one randomly from the database.
If the monster already has the specified type, the effect fails gracefully
with a localized failure message.

**Parameters**

- `objectives`: Colon-separated string specifying which monsters are
  affected. Examples:
    - `enemy_monster` → changes only the enemy's type.
    - `own_monster` → changes only the user's type.
    - `enemy_monster:own_monster` → changes both the enemy's and the user's type.
- `element`: The new element to assign.
    - Can be a specific element (e.g., `fire`, `wood`).
    - Or `random` to select a random element from the database.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/switch.py` (GPL-3.0).*

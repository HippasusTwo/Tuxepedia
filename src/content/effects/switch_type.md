---
title: Switch Type
---

## In the game's code

Applies the "switch_type" effect to an item.

This effect changes the elemental type of the target monster. The new
type can be explicitly specified or chosen randomly from the available
elements in the database. If the target already has the specified type,
no change is applied.

**Parameters**

- `element`: String representing the new type to assign.
    - Can be a specific element (e.g., `wood`, `water`).
    - Or `random` to select a random element from the database.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/switch_type.py` (GPL-3.0).*

---
title: Park
---

## In the game's code

Applies the "park" effect to an item.

This effect handles special item interactions within the park system,
such as capturing monsters, using dolls, or offering food. The behavior
depends on the specified `method`.

**Parameters**

    - `method`: Determines the type of park interaction.
    - `capture`: Attempts to capture the target monster using formulas
      for status, device modifiers, and shake checks.
    - `doll`: Applies item modifiers to the encounter, typically affecting
      monster behavior.
    - `food`: Applies item modifiers to the encounter, typically making
      monsters easier to approach or capture.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/park.py` (GPL-3.0).*

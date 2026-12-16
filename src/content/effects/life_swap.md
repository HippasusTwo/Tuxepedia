---
title: Life Swap
---

`life_swap` Swaps the current HP amounts of the two monsters. The user receives the target's HP (up to the user's max HP), and the target receives the user's HP (up to the target's max HP). *(No such examples yet.)*

*From [Techniques](../../pages/techniques/#Effects).*

## In the game's code

Applies the "life_swap" effect to a technique.

This effect exchanges the current HP values of the user and the target.
Each monster receives the other's HP, capped at its own maximum HP.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/life_swap.py` (GPL-3.0).*

---
title: Foresight
---

`foresight x` The technique is reused x turns later, with Power x. *(No such examples yet.)*

*From [Techniques](../../pages/techniques/#Effects).*

## In the game's code

Applies the "foresight" effect to a technique.

This effect schedules the technique to be reused after a specified number
of turns. The technique's power is set equal to the number of turns
delayed, allowing it to be planned ahead for a guaranteed increase.

**Parameters**

- `turn`: The number of turns after which the technique will be reused.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/foresight.py` (GPL-3.0).*

---
title: Money
---

`money` On a hit, gain dollars equal to the HP damage done. On a miss, user loses HP equal to the damage that would have been done. <a href="Gold_Digger" class="wikilink" title="Gold Digger">Gold Digger</a> is currently the only technique to use this effect.

*From [Techniques](../../pages/techniques/#Effects).*

## In the game's code

Applies the "money" effect to a technique.

This effect either rewards the player with money if the technique
successfully hits, or damages the user monster if the technique fails.
The amount of money gained or damage dealt is equal to the calculated
damage value.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/money.py` (GPL-3.0).*

---
title: Photogenesis
---

`photogenesis x, y, z` Heals the user based on time of day. The entry specifies the start hour (x), peak hour (y, when healing is greatest) and end hour (z). Healing is skipped if the user is indoors, the technique misses, or the user is at full health. <a href="Solar_Synthesis" class="wikilink" title="Solar Synthesis">Solar Synthesis</a> heals the user via `photogenesis 6,12,18`.

*From [Techniques](../../pages/techniques/#Effects).*

## In the game's code

Applies the "photogenesis" effect to a technique.

This effect heals the user based on the time of day, with maximum
healing occurring at the specified `peak_hour`. Healing is skipped
if the user is indoors, the technique misses, or the user is already
at full health.

**Parameters**

- `start_hour`: The hour when healing begins.
- `peak_hour`: The hour of maximum healing.
- `end_hour`: The hour when healing ends.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/photogenesis.py` (GPL-3.0).*

---
title: Food Preference
---

## In the game's code

Applies a bond change based on the target monster's food preferences.

This effect compares the provided warm and cold tastes against the monster's
own tastes. Matching preferences increase bond, opposite tastes decrease it,
and neutral combinations apply an average change. Opposites are determined
using the configured taste map.

Tastes are identified by slug (`salty`, `sweet`, ...). The `taste_`
prefixed form used by translation msgids is accepted as well.

**Parameters**

- `warm`: The warm taste to compare (string).
- `cold`: The cold taste to compare (string).

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/food_preference.py` (GPL-3.0).*

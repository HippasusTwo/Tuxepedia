---
title: Life Share
for_techniques: true
---

`life_share` Shares the current HP amounts of the two monsters. The direction of the sharing is determined by the \`direction\` attribute, which can be either "user_to_target" or "target_to_user". The method of the sharing is determined by the \`method\` attribute, which can be either "weighted", "geometric" or "simple". <a href="Data_Swap" class="wikilink" title="Data Swap">Data Swap</a> is currently the only technique to use this effect.

## In the game's code

Applies the "life_share" effect to a technique.

This effect redistributes HP between the user and the target based on
the specified direction and averaging method. It allows monsters to
share their current HP values in different ways, potentially balancing
health between them.

**Parameters**

- `direction`: Determines the flow of HP sharing.
    - `user_to_target`: The user's HP is shared with the target.
    - `target_to_user`: The target's HP is shared with the user.
- `method`: Determines how HP values are averaged.
    - `weighted`: Weighted average based on each monster's maximum HP.
    - `geometric`: Geometric mean, favoring lower HP values.
    - `simple`: Simple arithmetic average of both HP values.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/life_share.py` (GPL-3.0).*

---
title: Remove
---

`remove x, y` Remove y condition from x (own monster, enemy monster or both). Can indicate a single condition or multiple, or use "positive", "negative" or "all". <a href="Feint" class="wikilink" title="Feint">Feint</a> removes positive conditions from the enemy.

*From [Techniques](../../pages/techniques/#Effects).*

## In the game's code

Applies the "remove" effect to a technique.

This effect attempts to remove one or more status effects from the
specified targets. The status to be removed can be a specific slug
(e.g., `enraged`), or a category such as `positive`, `negative`,
or `all`.

**Parameters**

- `status`: Determines which status effect(s) to remove.
    - Specific slug (e.g., `enraged`): Removes only that status.
    - `positive`: Removes only positive status effects.
    - `negative`: Removes only negative status effects.
    - `all`: Removes all status effects.
- `objectives`: Colon-separated string specifying which monsters are
  affected. Examples:
    - `own_monster` → removes statuses from the user.
    - `enemy_monster` → removes statuses from the target.
    - `enemy_monster:own_monster` → removes statuses from both.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/remove.py` (GPL-3.0).*

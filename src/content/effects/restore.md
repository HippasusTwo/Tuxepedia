---
title: Restore
contributors:
- Jaskrendix
- Sanglorian
wiki_title: Restore
---

Remove any condition.

## In the game's code

Applies the "restore" effect to an item.

This effect removes one or more status effects from the target monster.
It can clear all statuses, or selectively remove only positive or
negative statuses depending on the specified category.

**Parameters**

    - `category`: Determines which statuses to remove.
    - `None`: Removes all statuses.
    - `positive`: Removes only positive statuses.
    - `negative`: Removes only negative statuses.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/restore.py` (GPL-3.0).*

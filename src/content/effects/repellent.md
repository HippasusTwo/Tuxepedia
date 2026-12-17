---
title: Repellent
---

## In the game's code

Applies the "repellent" effect to an item.

This effect prevents wild encounters for a specified number of steps
after the item is used. It works by registering a step tracker that
counts down until the repellent expires.

**Parameters**

- `steps`: Float value representing how many steps the repellent
  will last before wearing off.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/repellent.py` (GPL-3.0).*

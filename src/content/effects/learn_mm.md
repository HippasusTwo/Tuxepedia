---
title: Learn MM
contributors:
- Jaskrendix
wiki_title: Learn MM
---

Teaches the target a random type technique.

## In the game's code

Applies the "learn_mm" effect to a monster.

This effect teaches the target a random technique of the specified
element type. Techniques are chosen from the database, excluding
reserved categories and moves the monster already knows.

**Parameters**

- `element`: The elemental type of the technique to learn
  (e.g., `wood`, `water`, `fire`).

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/learn_mm.py` (GPL-3.0).*

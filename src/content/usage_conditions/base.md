---
title: Base
---

## In the game's code

Evaluates a Monster or Technique against specified attributes.

**Parameters**

- `source`: The attribute set to check (e.g. `tags`, `types`, `shape`, `terrains`, `species`).
- `options`: A colon-separated list of expected values or negations (e.g. `water:!fire`).
- `match`: Flag determining evaluation mode. `"true"` requires all conditions to match, `"false"` requires any.

**Returns**

- `True` if the target's attributes satisfy the given options.
- `False` otherwise.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/conditions/base.py` (GPL-3.0).*

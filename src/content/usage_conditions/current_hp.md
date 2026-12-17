---
title: Current HP
---

## In the game's code

Compares the Monster's hit point ratio against a specified value.

**Parameters**

- `operator`: The comparison operator (e.g. `<`, `>`, `<=`, `>=`).
- `hp`: A floating-point value between 0.0 and 1.0 representing the HP ratio
to compare against. The Monster's HP ratio is defined as
`current_hp / max_hp`.

**Returns**

- `True` if the comparison evaluates successfully.
- `False` otherwise.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/conditions/current_hp.py` (GPL-3.0).*

---
title: Has Evolution
---

## In the game's code

Checks whether the target Monster has an evolution ahead of it.

Where `can_evolve` asks whether the Monster meets its evolution
criteria right now, this asks only whether an evolution remains open to
it at all, however far off.

**Returns**

- `True` if the Monster has an evolution it has not taken.
- `False` if it is fully evolved, has no evolution paths, or has had
  them all blocked.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/conditions/has_evolution.py` (GPL-3.0).*

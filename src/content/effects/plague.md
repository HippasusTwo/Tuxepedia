---
title: Plague
for_techniques: true
---

## In the game's code

Applies the "plague" effect to a technique.

This effect attempts to infect the target monster with a specific
plague defined in the external configuration file `plagues.yaml`.
Each plague has properties such as spreadness, combat messages, and
potential minor effects. The effect may also attempt to cure the
plague after infection.

**Parameters**

- `plague_slug`: The slug identifier of the plague to apply.
  Used to look up plague properties (e.g., spreadness, messages)
  from the configuration file.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/plague.py` (GPL-3.0).*

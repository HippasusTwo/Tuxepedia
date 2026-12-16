---
title: Stat Change
for_techniques: true
---

## In the game's code

Applies the "statchange" status effect.

This effect modifies one or more combat-relevant stats of a monster
during battle. Changes can be applied either through direct value-based
operations (e.g., add, subtract, divide) or through step-based scaling
relative to the stat's base value. Step-based scaling supports clamping
via `max_step_limit` to maintain balance.

**Supported Stats**

- `speed`
- `armour`
- `melee`
- `ranged`
- `dodge`
- `hp` → modifies permanent base HP
- `current_hp` → modifies runtime health

**Parameters (per stat modifier)**

- `value`: Float, direct adjustment applied to the stat (ignored if `step` is used).
- `step`: Integer, step delta for scaling (e.g., +2 steps to speed).
- `max_deviation`: Optional integer, adds randomness to `step` or `value`.
- `max_step_limit`: Float, maximum cumulative scaling boundary (e.g., ±0.5 for ±50%).
- `scaling_mode`: String, either `linear` (base * (1 + step)) or `nonlinear` (tiered multipliers).
- `operation`: String, arithmetic operation for value logic (`add`, `subtract`, `divide`).
- `overridetofull`: Boolean, if `True` and stat is HP, restores current HP to maximum.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/statchange.py` (GPL-3.0).*

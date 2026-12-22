---
title: Stuck
txmn_id: 18
positive_or_negative: Negative
response_to_positive_condition: Replace
response_to_negative_condition: Replace
text_when_gained: NAME is stuck in place.
effects:
- type: stuck
  parameters:
  - '2'
  - melee:touch
sort: meta
contributors:
- Sanglorian
wiki_title: Stuck
---

Cannot Retreat or Switch. Melee and Touch techniques have their Power and Potency halved.

## In the game's code

Applies the "stuck" status effect.

This effect reduces the effectiveness of certain techniques (e.g.,
melee or touch-based moves) by lowering their potency and power.
It simulates a monster being hindered or immobilized, making its
physical attacks weaker while the status is active.

**Parameters**

- `divisor`: Float value used to reduce potency and power.
    - Must be non-zero.
    - Example: `2.0` halves the potency and power of affected moves.
- `ranges`: Colon-separated string specifying which technique ranges
  are affected (e.g., `melee:touch`).

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/stuck.py` (GPL-3.0).*

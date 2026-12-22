---
title: Grabbed
txmn_id: 5
positive_or_negative: Negative
response_to_positive_condition: Replace
response_to_negative_condition: Replace
text_when_gained: NAME is held tight.
effects:
- type: grabbed
  parameters:
  - '2'
  - ranged:reach
sort: meta
bond: true
contributors:
- Sanglorian
wiki_title: Grabbed
---

Cannot Retreat or Switch. Ranged and Reach techniques have their Power and Potency halved.

## In the game's code

Applies the "grabbed" status to a monster.

This effect reduces the potency and power of the monster's ranged or
reach techniques by dividing their default values with the specified
divisor. It represents being physically restrained, limiting the
effectiveness of certain moves.

**Parameters**

- `divisor`: The divisor used to reduce potency and power (must be non-zero).
- `ranges`: Colon-separated list of technique ranges affected
  (e.g. `ranged:reach`).

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/grabbed.py` (GPL-3.0).*

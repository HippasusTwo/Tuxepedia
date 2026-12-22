---
title: Spiky
txmn_id: 34
positive_or_negative: Negative
response_to_positive_condition: Replace
response_to_negative_condition: Replace
text_when_gained: NAME risks injury if it steps in.
text_when_triggered: "NAME is hurt by spikes!"
effects:
- type: spiky
  parameters:
  - '8'
sort: meta
contributors:
- Jaskrendix
- Sanglorian
wiki_title: Spiky
---

If the affected monster swaps in, it takes damage equal to 1/8th of its maximum HP.

## In the game's code

Applies the "spiky" status effect.

This effect damages an incoming monster when it is swapped into battle.
The damage is calculated as a fraction of the monster's maximum HP,
determined by the specified divisor.

**Parameters**

- `divisor`: Integer value used to calculate the damage.
    - Damage is calculated as `host.hp // divisor`.
    - Example: With a divisor of 8, the monster takes 1/8th of its maximum HP.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/spiky.py` (GPL-3.0).*

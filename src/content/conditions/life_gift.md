---
title: Life Gift
txmn_id: 33
positive_or_negative: Negative
response_to_positive_condition: Replace
response_to_negative_condition: Replace
text_when_gained: NAME's energy is being restored.
end_of_round_text: NAME has been infused with lifeforce.
effects:
- type: lifegift
  parameters:
  - '16'
sort: meta
bond: true
contributors:
- Jaskrendix
- Sanglorian
wiki_title: Life Gift
---

Allows a monster to transfer some of its HP to its target, acting differently than a traditional lifeleech effect. Unlike lifeleech, LifeGift heals the opponent while damaging the user, introducing a new layer of strategy and complexity to combat interactions.

## In the game's code

Applies the "lifegift" status effect.

This effect transfers HP from a linked monster to the host monster,
simulating a gift of life energy. The amount transferred is determined
by dividing the linked monster's HP by the specified divisor.

**Parameters**

- `divisor`: Integer value used to calculate the HP transfer amount.
    - The linked monster's HP is divided by this number to determine
      how much HP is gifted.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/lifegift.py` (GPL-3.0).*

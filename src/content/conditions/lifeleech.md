---
title: Lifeleech
txmn_id: 3
positive_or_negative: Negative
response_to_positive_condition: Replace
response_to_negative_condition: Replace
text_when_gained: NAME's lifeforce is being leeched.
end_of_round_text: NAME is having their lifeforce stolen.
effects:
- type: lifeleech
  parameters:
  - '16'
translations:
  es:
    name: Chupavidas
    text_when_gained: '{user} está absorbiendo la vida de {target}.'
    end_of_round_text: ¡{user} perdió salud por chupavidas!
sort: meta
bond: true
contributors:
- Sanglorian
wiki_title: Lifeleech
---

At End of Round, lose 1/16 of Max HP. Enemy heals the same amount.

## In the game's code

Applies the "lifeleech" status effect.

This effect drains HP from the host monster and transfers it to the
linked monster, simulating a leeching effect. The amount transferred
is determined by dividing the host's HP by the specified divisor.

**Parameters**

- `divisor`: Integer value used to calculate the HP transfer amount.
    - The host's HP is divided by this number to determine how much HP
      is leeched and given to the linked monster.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/lifeleech.py` (GPL-3.0).*

---
title: Wasting
txmn_id: 24
positive_or_negative: Negative
response_to_positive_condition: Replace
response_to_negative_condition: Replace
text_when_gained: NAME is afflicted by a wasting condition.
end_of_round_text: NAME is wasting away.
effects:
- type: wasting
  parameters:
  - '16'
sort: meta
contributors:
- Jaskrendix
- Sanglorian
wiki_title: Wasting
---

Take \#/16 of your maximum HP in damage each turn, where \# = the number of turns that you have had this condition.

## In the game's code

Applies the "wasting" status effect.

This effect causes a monster to lose a fraction of its maximum HP each
turn, with the damage increasing over time. The amount of damage scales
based on the number of turns the status has been active.

**Parameters**

- `divisor`: Integer divisor used to calculate base damage.
    - Example: With `divisor = 16`, the monster takes
      `(max_hp / 16) * nr_turn` damage each turn.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/wasting.py` (GPL-3.0).*

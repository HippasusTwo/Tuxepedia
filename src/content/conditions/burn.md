---
title: Burn
txmn_id: 22
positive_or_negative: Negative
response_to_positive_condition: Replace
response_to_negative_condition: Replace
text_when_gained: NAME is burned.
end_of_round_text: NAME takes damage from burns.
effects:
- type: burnt
  parameters:
  - '8'
  - weakest
sort: meta
step_interval: 10
step_effect_type: flat_damage
step_effect_value: 1.0
modifiers:
- attribute: type
  values:
  - fire
  multiplier: 0.0
  source: fire immunity
- attribute: type
  values:
  - frost
  multiplier: 2.0
  source: fire extra damage
behaviors:
  persists_after_combat: true
contributors:
- Jaskrendix
- Sanglorian
wiki_title: Burn
---

At End of Round, lose 1/8 of Max HP. Fire-element monsters take no damage from the Burned condition. Frost-element monsters take double damage from the Burned condition.

## In the game's code

Applies the burnt status to a target based on a calculated damage multiplier.

**Parameters**

- `divisor`: Determines how much HP is lost. Damage is calculated as
  `target.hp / divisor`.
- `mode`: Strategy used to evaluate modifiers against the target.
  Must be one of: `first`, `weakest`, `strongest`, `average`,
  or `cumulative`.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/burnt.py` (GPL-3.0).*

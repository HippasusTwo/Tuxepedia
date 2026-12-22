---
title: Poisoned
txmn_id: 2
positive_or_negative: Negative
response_to_positive_condition: Replace
response_to_negative_condition: Replace
text_when_gained: NAME is poisoned.
end_of_round_text: NAME takes damage from the poison.
effects:
- type: poisoned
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
  - venom
  multiplier: 0.0
  source: poison immunity
behaviors:
  persists_after_combat: true
contributors:
- Sanglorian
wiki_title: Poisoned
---

At End of Round, lose 1/8 of Max HP. Venom-element monsters take no damage from the Poisoned condition.

Plays ![](/files/Drip%20green.gif "Drip_green.gif") over a monster taking damage from the poison.

## In the game's code

Applies the "poisoned" status effect.

This effect reduces the target's HP over time based on a calculated
damage multiplier. The amount of damage depends on the target's maximum
HP and the chosen modifier evaluation strategy. If the calculated damage
is greater than zero, the target becomes poisoned; otherwise, the status
fails to apply and is cleared.

**Parameters**

- `divisor`: Integer value used to determine base damage.
    - Damage is calculated as `target.hp / divisor`.
- `mode`: Strategy used to evaluate modifiers against the target.
  Must be one of:
    - `first`: Uses the first applicable modifier.
    - `weakest`: Uses the weakest modifier.
    - `strongest`: Uses the strongest modifier.
    - `average`: Uses the average of all modifiers.
    - `cumulative`: Uses the cumulative effect of all modifiers.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/poisoned.py` (GPL-3.0).*

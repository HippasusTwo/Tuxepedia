---
title: Charged Up
txmn_id: 9
positive_or_negative: Positive
response_to_positive_condition: Block
response_to_negative_condition: Block
response_to_technique_use: Exhausted
text_when_gained: NAME is fully charged.
speed_multiplier: 2
melee_multiplier: 2
ranged_multiplier: 2
armour_multiplier: 2
dodge_multiplier: 2
effects:
- type: statchange
- type: chargedup
stat_modifiers:
  armour:
    value: 2
    operation: '*'
  dodge:
    value: 2
    operation: '*'
  melee:
    value: 2
    operation: '*'
  ranged:
    value: 2
    operation: '*'
  speed:
    value: 2
    operation: '*'
sort: meta
contributors:
- Sanglorian
wiki_title: Charged Up
---

Speed, Melee, Ranged, Armor and Dodge all doubled.

## In the game's code

Applies the "charged up" status to a monster.

This effect clears existing statuses and, if a follow-up status is defined
(`on_tech_use`), applies it when the monster performs a technique.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/chargedup.py` (GPL-3.0).*

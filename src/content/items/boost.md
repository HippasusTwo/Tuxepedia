---
title: Boost
item_category:
- Combat Consumable
target:
- player
cost: 550
usable_in:
- combat
consumable: true
variants:
- name: Boost Armor
  stat: armour
  description: For the rest of the combat, increase Armor by two stages.
- name: Boost Dodge
  stat: dodge
  description: For the rest of the combat, increase Dodge by two stages.
- name: Boost Melee
  stat: melee
  description: For the rest of the combat, increase Melee by two stages.
- name: Boost Ranged
  stat: ranged
  description: For the rest of the combat, increase Ranged by two stages.
- name: Boost Speed
  stat: speed
  description: For the rest of the combat, increase Speed by two stages.
effects:
- type: statchange
stat_modifiers:
  '{name}':
    step: 2
sort: utility
behaviors:
  resellable: true
sources:
- Sanglorian
- Catch Challenger
source_explanation: Sprite adapted by Sanglorian from a sprite from Catch Challenger (CC BY), art director Jordan Brule. Project developer Herman Brule.
contributors:
- Jaskrendix
- Sanglorian
- ShadowApex
---

Each raises one stat by two stages for the rest of the battle.

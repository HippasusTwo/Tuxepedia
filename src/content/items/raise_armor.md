---
title: Raise Armor
item_category:
- Out of Combat Consumable
target:
- player
cost: 10000
usable_in:
- world
description: Learn the hardness of the diamond. Train Armor.
consumable: true
effects:
- type: give_tp
  parameters:
  - armour
  - '50'
conditions:
- type: has_tp_room
  parameters:
  - armour
  operator: is
sort: utility
behaviors:
  resellable: true
sources:
- MELLE
- Clint Bellanger
source_explanation: Art by MELLE. Sprite by Clint Bellanger.
contributors:
- Jaskrendix
- Sanglorian
- ShadowApex
wiki_title: Raise Armor
---

Raises Armor by 50 Training Points.

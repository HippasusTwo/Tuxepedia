---
title: Raise Ranged
item_category:
- Out of Combat Consumable
target:
- player
cost: 10000
usable_in:
- world
description: Learn the aim of the emerald. Train Ranged.
consumable: true
spyder_campaign: Found on Route 4 (box)
effects:
- type: give_tp
  parameters:
  - ranged
  - '50'
conditions:
- type: has_tp_room
  parameters:
  - ranged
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
wiki_title: Raise Ranged
---

Raises Ranged by 50 Training Points.

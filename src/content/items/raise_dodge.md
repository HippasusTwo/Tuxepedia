---
title: Raise Dodge
item_category:
- Out of Combat Consumable
target:
- player
cost: 10000
usable_in:
- world
description: Learn the iridescence of the opal. Train Dodge.
consumable: true
effects:
- type: give_tp
  parameters:
  - dodge
  - '50'
conditions:
- type: has_tp_room
  parameters:
  - dodge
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
wiki_title: Raise Dodge
---

Raises Dodge by 50 Training Points.

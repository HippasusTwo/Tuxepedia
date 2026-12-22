---
title: Raise HP
item_category:
- Out of Combat Consumable
target:
- player
cost: 10000
usable_in:
- world
description: Learn the bulk and abundance of quartz. Train HP.
consumable: true
effects:
- type: give_tp
  parameters:
  - hp
  - '50'
conditions:
- type: has_tp_room
  parameters:
  - hp
  operator: is
sort: utility
behaviors:
  resellable: true
sources:
- Sanglorian
- Henrique Lazarini
source_explanation: Adapted by Sanglorian from a sprite by Henrique Lazarini.
contributors:
- Jaskrendix
- Sanglorian
- ShadowApex
wiki_title: Raise HP
---

Raises HP by 50 Training Points.

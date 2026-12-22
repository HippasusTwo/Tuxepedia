---
title: Raise Speed
item_category:
- Out of Combat Consumable
target:
- player
cost: 10000
usable_in:
- world
description: Learn the reflexes of the spinel. Train Speed.
consumable: true
effects:
- type: give_tp
  parameters:
  - speed
  - '50'
conditions:
- type: has_tp_room
  parameters:
  - speed
  operator: is
sort: utility
behaviors:
  resellable: true
sources:
- Clint Bellanger
source_explanation: Sprite by Clint Bellanger.
contributors:
- Jaskrendix
- Sanglorian
wiki_title: Raise Speed
---

Raises Speed by 50 Training Points.

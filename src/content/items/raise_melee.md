---
title: Raise Melee
item_category:
- Out of Combat Consumable
target:
- player
cost: 10000
usable_in:
- world
description: Learn the anger of the ruby. Train Melee.
consumable: true
spyder_campaign: Found in Cotton Tunnel (box)
effects:
- type: give_tp
  parameters:
  - melee
  - '50'
conditions:
- type: has_tp_room
  parameters:
  - melee
  operator: is
sort: utility
behaviors:
  resellable: true
sources:
- Sanglorian
- MELLE
- Superpowers Asset Packs
source_explanation: Art by MELLE. Sprite adapted by Sanglorian from the Superpowers Asset Packs.
contributors:
- Jaskrendix
- Sanglorian
- ShadowApex
wiki_title: Raise Melee
---

Raises Melee by 50 Training Points.

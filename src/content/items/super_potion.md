---
title: Super Potion
txmn_id: 2
item_category:
- Medicine
target:
- player
cost: 300
requirements: target HP < 0, target HP > 1.0
usable_in:
- world
- combat
description: Heals a monster by 100 HP.
consumable: true
spyder_campaign: Found on Route 4 and Route A (boxes); sold at Leather, Flower, and Timber Scoop
effects:
- type: heal
  parameters:
  - '100'
  - fixed
conditions:
- type: current_hp
  parameters:
  - <
  - '1.0'
  operator: is
- type: current_hp
  parameters:
  - '>'
  - '0'
  operator: is
sort: potion
behaviors:
  resellable: true
contributors:
- Jaskrendix
- Sanglorian
- ShadowApex
wiki_title: Super Potion
---

---
title: Mega Potion
item_category:
- Medicine
target:
- player
cost: 500
requirements: target HP < 0, target HP > 1.0
usable_in:
- world
- combat
description: Heals a monster by 200 HP.
consumable: true
spyder_campaign: Sold at Flower, Timber, and Candy Scoop
effects:
- type: heal
  parameters:
  - '200'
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
wiki_title: Mega Potion
---

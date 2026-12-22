---
title: Revive
item_category:
- Medicine
target:
- player
cost: 1000
requirements: target unconscious
usable_in:
- world
- combat
description: Revives knocked out Tuxemon and restores half HP.
consumable: true
spyder_campaign: Sold at Paper, Cotton, Leather, Flower, Timber, and Candy Scoop
effects:
- type: restore
- type: heal
  parameters:
  - '0.5'
  - percentage
conditions:
- type: current_hp
  parameters:
  - ==
  - '0'
  operator: is
- type: status
  parameters:
  - faint
  operator: is
sort: potion
behaviors:
  resellable: true
sources:
- ryanhanli
source_explanation: Sprite by ryanhanli.
contributors:
- Jaskrendix
- Sanglorian
wiki_title: Revive
---

---
title: Restoration
item_category:
- Medicine
target:
- player
cost: 400
usable_in:
- world
- combat
description: Remove any condition currently affecting the target.
consumable: true
spyder_campaign: Found in City Park (box); given after the bee-sting event at Cott's Candy Inn; given randomly by Eliane in Candy Town
effects:
- type: restore
conditions:
- type: has_status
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
- Sanglorian
- ShadowApex
wiki_title: Restoration
---

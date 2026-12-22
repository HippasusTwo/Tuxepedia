---
title: Potion
txmn_id: 1
item_category:
- Medicine
target:
- player
cost: 100
requirements: target HP < 0, target HP > 1.0
usable_in:
- world
- combat
description: Heals a monster by 50 HP.
consumable: true
spyder_campaign: Found in City Park (two boxes) and in the Mansion top floor (box); given by trainer Broer in Greenwash after defeating them; given randomly by Eliane in Candy Town; sold at Paper and Cotton Scoop
effects:
- type: heal
  parameters:
  - '50'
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
wiki_title: Potion
---

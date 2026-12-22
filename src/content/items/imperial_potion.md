---
title: Imperial Potion
item_category:
- Medicine
target:
- player
cost: 1000
requirements: target HP < 0, target HP > 1.0
usable_in:
- world
- combat
description: Heals a monster by 500 HP.
consumable: true
spyder_campaign: Found in Cotton Tunnel (box); sold at Candy Scoop
effects:
- type: heal
  parameters:
  - '500'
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
translations:
  es:
    name: Poción Imperial
    description: Cura a un monstruo 350 HP.
sort: potion
behaviors:
  resellable: true
contributors:
- Jaskrendix
- Sanglorian
wiki_title: Imperial Potion
---

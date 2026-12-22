---
title: Sledgehammer
item_category:
- Exploration Item
usable_in:
- world
description: Smash apart gray boulders.
key_item: true
spyder_campaign: Given by trainer Zoolander on Route 3 after defeating them; smashes a boulder blocking Route 3 exit.
effects:
- type: remove_entity
conditions:
- type: facing_sprite
  parameters:
  - boulder
  operator: is
sort: utility
behaviors:
  consumable: false
  requires_monster_menu: false
sources:
- BizmasterStudios
- Sanglorian
source_explanation: Sprite adapted by Sanglorian from BizmasterStudios' 32x32px sprites.
contributors:
- Sanglorian
wiki_title: Sledgehammer
---

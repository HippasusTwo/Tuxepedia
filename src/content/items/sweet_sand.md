---
title: Sweet Sand
item_category:
- Morph Item
cost: 2000
usable_in:
- world
description: In parts of the world, people clean themselves with this fragrant, sudsy sand.
consumable: true
effects:
- type: evolve
conditions:
- type: can_evolve
  operator: is
- type: has_path
  parameters:
  - sweet_sand
  operator: is
sort: utility
behaviors:
  show_dialog_on_success: false
  resellable: true
contributors:
- Jaskrendix
- Sanglorian
wiki_title: Sweet Sand
---

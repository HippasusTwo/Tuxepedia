---
title: Stovepipe
item_category:
- Morph Item
cost: 2000
usable_in:
- world
description: A long iron pipe. Handling it leaves your hands sooty and ashen.
consumable: true
effects:
- type: evolve
conditions:
- type: can_evolve
  operator: is
- type: has_path
  parameters:
  - stovepipe
  operator: is
sort: utility
behaviors:
  show_dialog_on_success: false
  resellable: true
contributors:
- Jaskrendix
- Sanglorian
wiki_title: Stovepipe
---

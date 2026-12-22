---
title: Lima Pie
item_category:
- Morph Item
cost: 2000
usable_in:
- world
description: A tasty cake baked from lima berries.
consumable: true
effects:
- type: evolve
conditions:
- type: can_evolve
  operator: is
- type: has_path
  parameters:
  - lima_pie
  operator: is
sort: utility
behaviors:
  show_dialog_on_success: false
  resellable: true
sources:
- Catch Challenger
source_explanation: Sprite from Catch Challenger.
contributors:
- Sanglorian
wiki_title: Lima Pie
---

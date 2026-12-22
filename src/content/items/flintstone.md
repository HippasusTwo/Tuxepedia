---
title: Flintstone
item_category:
- Morph Item
cost: 2000
usable_in:
- world
description: A flaky stone used to make stone tools and start fires. Not at the same time.
consumable: true
effects:
- type: evolve
conditions:
- type: can_evolve
  operator: is
- type: has_path
  parameters:
  - flintstone
  operator: is
sort: utility
behaviors:
  show_dialog_on_success: false
  resellable: true
contributors:
- Jaskrendix
- Sanglorian
wiki_title: Flintstone
---

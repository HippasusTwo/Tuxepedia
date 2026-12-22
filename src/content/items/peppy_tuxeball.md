---
title: Peppy Tuxeball
item_category:
- Capture Item
cost: 450
usable_in:
- combat
description: Upon capture, the tuxemon's positive taste changes to peppy.
consumable: true
effects:
- type: capture
capture_device:
  capdev_effects:
  - target_attribute: taste_warm
    operation: set
    value: peppy
conditions:
- type: wild_monster
  operator: is
- type: base
  parameters:
  - species
  - '!threat'
  operator: is
sort: utility
behaviors:
  throwable: true
  resellable: true
contributors:
- Jaskrendix
- Sanglorian
wiki_title: Peppy Tuxeball
---

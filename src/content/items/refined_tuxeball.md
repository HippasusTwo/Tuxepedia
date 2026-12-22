---
title: Refined Tuxeball
item_category:
- Capture Item
cost: 450
usable_in:
- combat
description: Upon capture, the tuxemon's positive taste changes to refined.
consumable: true
effects:
- type: capture
capture_device:
  capdev_effects:
  - target_attribute: taste_warm
    operation: set
    value: refined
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
sources:
- Tamashihoshi
- Jaskrendix
source_explanation: Original sprite by tamashihoshi. Adapted by Jaskrendix.
contributors:
- Jaskrendix
- Sanglorian
wiki_title: Refined Tuxeball
---

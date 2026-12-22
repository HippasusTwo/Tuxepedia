---
title: Candy Tuxeball
item_category:
- Capture Item
usable_in:
- combat
description: Captures Tuxemon and increases its level by one upon capture.
cost: 1000
consumable: true
effects:
- type: capture
capture_device:
  capdev_effects:
  - target_attribute: level
    operation: increment
    value: 1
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
wiki_title: Candy Tuxeball
---

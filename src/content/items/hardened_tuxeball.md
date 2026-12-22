---
title: Hardened Tuxeball
item_category:
- Capture Item
cost: 350
usable_in:
- combat
description: Captures Tuxemon and it doesn't break when it fails.
consumable: true
effects:
- type: capture
capture_device:
  capdev_persistent_on_failure: true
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
wiki_title: Hardened Tuxeball
---

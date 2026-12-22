---
title: Water Tuxeball
item_category:
- Capture Item
cost: 250
type: Water
usable_in:
- combat
description: Captures more easily a Water Tuxemon.
consumable: true
effects:
- type: capture
capture_device:
  specific_element_modifiers:
    water: 1.5
  fallback_element_malus: 0.2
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
wiki_title: Water Tuxeball
---

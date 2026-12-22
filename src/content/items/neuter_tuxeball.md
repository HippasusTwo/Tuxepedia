---
title: Neuter Tuxeball
item_category:
- Capture Item
cost: 250
usable_in:
- combat
description: Captures more easily a Neuter Tuxemon.
consumable: true
effects:
- type: capture
capture_device:
  specific_gender_modifiers:
    neuter: 1.5
  fallback_gender_malus: 0.2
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
wiki_title: Neuter Tuxeball
---

---
title: Nocturnal Tuxeball
item_category:
- Capture Item
cost: 350
usable_in:
- combat
description: Captures more easily during nighttime, but its effectiveness is significantly reduced during the day.
consumable: true
spyder_campaign: Sold at Timber and Candy Scoop (stocked only at night)
effects:
- type: capture
capture_device:
  specific_variables_modifiers:
  - key: daytime
    value: 'false'
  fallback_variables_bonus: 1.5
  fallback_variables_malus: 0.2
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
- Jaskrendix
contributors:
- Jaskrendix
- Sanglorian
wiki_title: Nocturnal Tuxeball
---

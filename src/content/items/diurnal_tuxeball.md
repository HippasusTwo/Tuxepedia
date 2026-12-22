---
title: Diurnal Tuxeball
item_category:
- Capture Item
cost: 350
usable_in:
- combat
description: Captures more easily during daytime, but its effectiveness is significantly reduced during the night.
consumable: true
spyder_campaign: Sold at Timber and Candy Scoop (stocked only during daytime)
effects:
- type: capture
capture_device:
  specific_variables_modifiers:
  - key: daytime
    value: 'true'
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
wiki_title: Diurnal Tuxeball
---

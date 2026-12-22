---
title: Omni Tuxeball
item_category:
- Capture Item
cost: 250
usable_in:
- combat
description: This odd Tuxeball increases the chance of succeeding if the opposing Tuxemon is the same type as yours, but has a decreased chance if they are different types.
consumable: true
effects:
- type: capture_combined
  parameters:
  - monster
  - omni
  - '0.3'
  - '1.4'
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
wiki_title: Omni Tuxeball
---

---
title: Majestic Tuxeball
item_category:
- Capture Item
cost: 600
usable_in:
- combat
description: The ultimate choice for catching even the most elusive tuxemon.
consumable: true
spyder_campaign: Sold at Timber and Candy Scoop
effects:
- type: capture
capture_device:
  specific_capdev_modifier: 2.0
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
wiki_title: Majestic Tuxeball
---

Modifier is equal to 2 (<a href="Tuxeball" class="wikilink" title="Tuxeball">Tuxeball</a> is 1)

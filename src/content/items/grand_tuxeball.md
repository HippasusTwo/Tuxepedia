---
title: Grand Tuxeball
item_category:
- Capture Item
cost: 500
usable_in:
- combat
description: Offers an even higher capture rate than the Lavish Tuxeball.
consumable: true
spyder_campaign: Found in the Mansion basement (box); sold at Flower and Timber Scoop
effects:
- type: capture
capture_device:
  specific_capdev_modifier: 1.75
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
wiki_title: Grand Tuxeball
---

Modifier is equal to 1.75 (<a href="Tuxeball" class="wikilink" title="Tuxeball">Tuxeball</a> is 1)

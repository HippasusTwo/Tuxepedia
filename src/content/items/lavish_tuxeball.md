---
title: Lavish Tuxeball
item_category:
- Capture Item
cost: 300
usable_in:
- combat
description: Boasts a significantly higher capture rate than the Noble Tuxeball.
consumable: true
spyder_campaign: Sold at Leather and Flower Scoop
effects:
- type: capture
capture_device:
  specific_capdev_modifier: 1.5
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
wiki_title: Lavish Tuxeball
---

Modifier is equal to 1.5 (<a href="Tuxeball" class="wikilink" title="Tuxeball">Tuxeball</a> is 1)

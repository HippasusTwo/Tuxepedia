---
title: Noble Tuxeball
item_category:
- Capture Item
cost: 200
usable_in:
- combat
description: A moderate upgrade to the standard Tuxeball.
consumable: true
spyder_campaign: Sold at Leather Scoop
effects:
- type: capture
capture_device:
  specific_capdev_modifier: 1.25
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
wiki_title: Noble Tuxeball
---

Modifier is equal to 1.25 (<a href="Tuxeball" class="wikilink" title="Tuxeball">Tuxeball</a> is 1)

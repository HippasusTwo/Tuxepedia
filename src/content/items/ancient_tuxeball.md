---
title: Ancient Tuxeball
item_category:
- Capture Item
usable_in:
- combat
description: This Tuxeball was made a long time ago and is capable of catching any Tuxemon without fail.
consumable: true
effects:
- type: capture
capture_device:
  specific_capdev_modifier: 99.0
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
sources:
- Tamashihoshi
source_explanation: Sprite by tamashihoshi.
contributors:
- Jaskrendix
- Sanglorian
wiki_title: Ancient Tuxeball
---

Modifier is equal to 99 (<a href="Tuxeball" class="wikilink" title="Tuxeball">Tuxeball</a> is 1)

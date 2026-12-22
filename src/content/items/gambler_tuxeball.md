---
title: Gambler Tuxeball
item_category:
- Capture Item
cost: 400
usable_in:
- combat
description: This tuxeball is known for its unpredictable nature. Its catch rate fluctuates wildly, with the chance of capturing a tuxemon ranging from extremely low to exceptionally high.
consumable: true
effects:
- type: capture
capture_device:
  random_bounds:
  - 0.0
  - 2.0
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
wiki_title: Gambler Tuxeball
---

It randomly generates a modifier between 0.0 and 2.0.

---
title: Move Module
item_category:
- Technique Teaching Item
type: (Element)
usable_in:
- world
description: Technique Manual that teaches a random technique.
consumable: true
spyder_campaign: Not planned.
variant_name: Move Module ({name})
variants:
- element: earth
- element: fire
- element: metal
- element: water
- element: wood
cost: 1000
effects:
- type: learn_mm
  parameters:
  - '{name}'
conditions:
- type: base
  parameters:
  - types
  - '{name}'
  operator: is
sort: utility
behaviors:
  resellable: true
sources:
- Catch Challenger
source_explanation: Sprites by Catch Challenger
contributors:
- Sanglorian
wiki_title: Move Module
---

A **Move Module** is a consumable item from which you learn a random technique. Each module is for one element: it can only be used on a monster of that element, and it teaches a random technique of that element that the monster doesn't already know.

The game has a Move Module for five elements, but none is given out anywhere in the game's maps yet.

Sprite sheet is in order: Earth (also usable for Venom and Sky), Fire (Lightning and Heroic), Metal (Cosmic and Shadow), Water (Frost), Wood (Normal).

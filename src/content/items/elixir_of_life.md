---
title: Elixir of Life
item_category:
- Held Item
requirements: has_evolution
description: Holding this item keeps a monster in juvenile form indefinitely, increasing its Armor and Dodge stats.
effects:
- type: buff
  parameters:
  - armour
  - '0.5'
- type: buff
  parameters:
  - dodge
  - '0.5'
conditions:
- type: has_evolution
  operator: is
sort: utility
behaviors:
  consumable: false
  holdable: true
  block_evolution: true
sources:
- Sanglorian
contributors:
- Sanglorian
wiki_title: Elixir of Life
---

Only monsters that have at least one more stage of evolution to go can hold this item. Doing so stops them from evolving further and, in combat, buffs their Armor and Dodge stats by 50%.

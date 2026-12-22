---
title: Technical Manual (Element)
item_category:
- Technique Teaching Item
cost: 2500
usable_in:
- world
description: Learn the particular technique of this element in this TM.
consumable: true
variant_name: Technical Manual ({name})
variants:
- element: earth
- element: fire
- element: metal
- element: water
- element: wood
conditions:
- type: base
  parameters:
  - types
  - '{name}'
  operator: is
sort: utility
behaviors:
  resellable: true
---

An elemental **Technical Manual** is meant to teach a technique of its element, and can only be used on a monster of that element.

In the game these have no effect yet: they don't say which technique they teach, so using one teaches nothing. None is given out anywhere in the game's maps. See <a href="Technical_Manual" class="wikilink" title="Technical Manual">Technical Manual</a> for the TMs that each teach one technique, and <a href="Move_Module" class="wikilink" title="Move Module">Move Module</a> for the elemental items that teach a random technique.

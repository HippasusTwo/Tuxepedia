---
title: Element Berry
item_category:
- Combat Consumable
cost: 450
type: (Element)
usable_in:
- combat
description: It changes monster type to Cosmic/Earth/etc.
consumable: true
spyder_campaign: Metal Berry — Found in the Mansion top floor (box)
variant_name: '{name} Berry'
variants:
- element: cosmic
- element: earth
- element: fire
- element: frost
- element: heroic
- element: lightning
- element: metal
- element: normal
- element: shadow
- element: sky
- element: venom
- element: water
- element: wood
effects:
- type: switch_type
  parameters:
  - '{name}'
conditions:
- type: base
  parameters:
  - types
  - '{name}'
  operator: not
sources:
- Sanglorian
- Josepharaoh99
source_explanation: Sprite by josepharaoh99. Colors tweaked by Sanglorian.
contributors:
- Sanglorian
wiki_title: Element Berry
---

There is one berry for each element. Sprite sheet is in alphabetical order: Cosmic, Earth, Fire, Frost, Heroic, Lightning, Metal, Normal, Shadow, Sky, Venom, Water, Wood.

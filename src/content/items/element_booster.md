---
title: Element Booster
item_category:
- Morph Item
usable_in:
- world
variant_name: '{name} Booster'
variants:
- element: earth
  description: It uses the power of Earth to morph a tuxemon into a different form.
- element: fire
  description: It uses the power of Fire to morph a tuxemon into a different form.
- element: metal
  description: It uses the power of Metal to morph a tuxemon into a different form.
- element: water
  description: It uses the power of Water to morph a tuxemon into a different form.
- element: wood
  description: It uses the power of Wood to morph a tuxemon into a different form.
effects:
- type: evolve
conditions:
- type: can_evolve
  operator: is
- type: has_path
  parameters:
  - '{name}'
  operator: is
sort: utility
behaviors:
  show_dialog_on_success: false
sources:
- Sanglorian
- Thekingphoenix
source_explanation: 'Earth Booster, Fire Booster, Metal Booster, Water Booster: Sprite by thekingphoenix. Colours adapted by Sanglorian. Wood Booster: Sprite by thekingphoenix.'
contributors:
- Jaskrendix
- Sanglorian
---

There is one booster for each of five elements.

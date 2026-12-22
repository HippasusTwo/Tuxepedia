---
title: Booster Tech
item_category:
- Morph Item
usable_in:
- world
description: An open source technology that allows you to morph tuxemon into a different form.
consumable: true
effects:
- type: evolve
conditions:
- type: can_evolve
  operator: is
- type: has_path
  parameters:
  - booster_tech
  operator: is
sort: utility
behaviors:
  show_dialog_on_success: false
sources:
- Catch Challenger
source_explanation: A sprite from Catch Challenger (CC BY), art director Jordan Brule. Project developer Herman Brule.
contributors:
- Jaskrendix
- Sanglorian
wiki_title: Booster Tech
---

Morphs Botbot into a random evolution.

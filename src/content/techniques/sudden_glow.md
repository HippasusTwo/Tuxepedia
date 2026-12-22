---
title: Sudden Glow
txmn_id: 67
blurb: The user emits a radiant light, healing itself and restoring its stamina.
completed:
- Complete
category:
- Special
type_1:
- Aether
sub_elements:
- Heroic
family:
- Exotic
speed: Normal
accuracy: 1.0
effects:
- type: statchange
  parameters:
  - own_monster
- type: give
  parameters:
  - recover
  - own_monster
- type: healing
stat_modifiers:
  ranged:
    step: -1
  dodge:
    step: -1
target:
  enemy_monster: false
  enemy_team: false
  enemy_trainer: false
  own_monster: true
  own_team: false
  own_trainer: false
healing_power: 2
potency: 1.0
recharge: 2
animation_target: Middle of the screen
tags:
- Light
- Healing
sort: damage
sources:
- Sanglorian
- Superpowers Asset Packs
source_explanation: Technique by Sanglorian. "Heal burst" animation by Superpowers Asset Packs.
contributors:
- Jaskrendix
- Sanglorian
- ShadowApex
wiki_title: Sudden Glow
---

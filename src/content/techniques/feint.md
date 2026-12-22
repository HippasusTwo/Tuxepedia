---
title: Feint
txmn_id: 36
blurb: The user feigns an attack, then strikes with a swift, surprise blow.
completed:
- Complete
category:
- Melee
type_1:
- Aether
sub_elements:
- Normal
family:
- Simple
speed: Normal
accuracy: 1.0
power: 1
effects:
- type: remove
  parameters:
  - positive
  - enemy_monster
- type: damage
- type: statchange
  parameters:
  - own_monster
stat_modifiers:
  dodge:
    step: 1
target:
  enemy_monster: true
  enemy_team: false
  enemy_trainer: false
  own_monster: false
  own_team: false
  own_trainer: false
potency: 1.0
recharge: 1
animation_target: Middle of the screen
tags:
- Sharp
- Speed
sort: damage
sources:
- Sanglorian
- Superpowers Asset Packs
source_explanation: Technique by Sanglorian. "Lightning bolt" animation by Superpowers Asset Packs.
contributors:
- Jaskrendix
- Sanglorian
wiki_title: Feint
---

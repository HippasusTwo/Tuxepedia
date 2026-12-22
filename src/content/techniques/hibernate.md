---
title: Hibernate
txmn_id: 45
blurb: The user falls into a restorative sleep.
completed:
- Complete
category:
- Special
type_1:
- Aether
sub_elements:
- Normal
family:
- Exotic
speed: Normal
accuracy: 1.0
effects:
- type: give
  parameters:
  - noddingoff
  - own_monster
- type: prop_healing
  parameters:
  - own_monster
  - '0.66'
target:
  enemy_monster: false
  enemy_team: false
  enemy_trainer: false
  own_monster: true
  own_team: false
  own_trainer: false
potency: 1.0
recharge: 3
animation_target: User
tags:
- Megafauna
sort: damage
sources:
- Sanglorian
contributors:
- Jaskrendix
- Sanglorian
wiki_title: Hibernate
---

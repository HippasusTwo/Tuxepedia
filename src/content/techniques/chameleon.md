---
title: Chameleon
txmn_id: 97
blurb: The user changes its type to Wood, while also creating a protective shell around itself.
completed:
- Complete
category:
- Special
type_1:
- Wood
type_2:
- Fire
sub_elements:
- Wood
family:
- Condition imposer
speed: Normal
accuracy: 1.0
effects:
- type: give
  parameters:
  - hardshell
  - own_monster
- type: switch
  parameters:
  - own_monster
  - wood
target:
  enemy_monster: false
  enemy_team: false
  enemy_trainer: false
  own_monster: true
  own_team: false
  own_trainer: false
potency: 1.0
recharge: 4
animation_target: Target
tags:
- Shapeshifter
sort: damage
sources:
- Jaskrendix
contributors:
- Jaskrendix
- Sanglorian
wiki_title: Chameleon
---

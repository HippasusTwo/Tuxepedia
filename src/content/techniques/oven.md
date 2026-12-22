---
title: Oven
txmn_id: 236
blurb: The user throws themselves into a fiery oven or pyre, then re-emerges to attack.
completed:
- Complete
category:
- Melee
type_1:
- Fire
sub_elements:
- Fire
family:
- Simple
speed: Normal
accuracy: 0.8
power: 0
effects:
- type: disappear
  parameters:
  - fire_ball
conditions:
- type: status
  parameters:
  - grabbed
  operator: not
- type: status
  parameters:
  - stuck
  operator: not
target:
  enemy_monster: true
  enemy_team: false
  enemy_trainer: false
  own_monster: false
  own_team: false
  own_trainer: false
potency: 1.0
recharge: 4
animation_target: User
tags:
- Flame
- Food
sort: damage
sources:
- HippasusTwo
contributors:
- HippasusTwo
- Jaskrendix
- Sanglorian
wiki_title: Oven
---

Mid or late game move?

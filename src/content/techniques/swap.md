---
title: Swap
internal: true
completed:
- Complete
category:
- Special
speed: Normal
accuracy: 0.0
power: 0.0
effects:
- type: swap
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
  enemy_monster: false
  enemy_team: false
  enemy_trainer: false
  own_monster: true
  own_team: false
  own_trainer: false
potency: 0.0
animation_target: User
sort: meta
---

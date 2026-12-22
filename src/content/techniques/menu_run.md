---
title: Run
internal: true
completed:
- Complete
category:
- Special
speed: Fast
accuracy: 0.0
power: 0.0
effects:
- type: run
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
  own_monster: false
  own_team: false
  own_trainer: false
potency: 0.0
sort: meta
---

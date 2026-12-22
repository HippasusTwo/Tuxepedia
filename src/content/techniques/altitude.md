---
title: Altitude
txmn_id: 180
blurb: Fly high out of reach, then dive with a powerful attack.
completed:
- Complete
category:
- Melee
type_1:
- Wood
type_2:
- Earth
sub_elements:
- Sky
family:
- Special
speed: Normal
accuracy: 0.8
effects:
- type: disappear
  parameters:
  - hawk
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
- Bird
sort: damage
sources:
- Jaskrendix
- Sanglorian
contributors:
- Jaskrendix
- Sanglorian
wiki_title: Altitude
---

<a href="Altitude" class="wikilink" title="Altitude">Altitude</a> is flying off and it's followed by <a href="Hawk" class="wikilink" title="Hawk">Hawk</a> where the monster lands. The monster is unable to fly off if under the effect <a href="Stuck" class="wikilink" title="Stuck">Stuck</a> or <a href="Grabbed" class="wikilink" title="Grabbed">Grabbed</a>.

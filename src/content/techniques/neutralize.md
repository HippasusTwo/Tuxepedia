---
title: Neutralize
txmn_id: 179
blurb: The battlefield is reset, with all conditions and other changes cleared.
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
speed: Fast
accuracy: 1.0
effects:
- type: remove
  parameters:
  - all
  - own_monster:enemy_monster
- type: reverse
  parameters:
  - enemy_team:own_team
target:
  enemy_monster: true
  enemy_team: false
  enemy_trainer: false
  own_monster: false
  own_team: false
  own_trainer: false
potency: 1.0
recharge: 1
animation_target: Target
tags:
- Universal
sort: damage
sources:
- Sanglorian
- Jaskrendix
contributors:
- Jaskrendix
- Sanglorian
wiki_title: Neutralize
---

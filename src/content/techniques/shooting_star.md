---
title: Shooting Star
txmn_id: 190
blurb: Heals the user's health by harnessing the energy of a shooting star streaking across the night sky.
completed:
- Complete
category:
- Special
type_1:
- Aether
sub_elements:
- Cosmic
family:
- Exotic
speed: Normal
accuracy: 1.0
power: 0
effects:
- type: photogenesis
  parameters:
  - '18'
  - '0'
  - '6'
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
animation_target: User
tags:
- Celestial
- Light
- Darkness
sort: damage
source_explanation: Stars falling animation by HippasusTwo
contributors:
- HippasusTwo
- Jaskrendix
wiki_title: Shooting Star
---

Photogenesis is a unique effect associated with this technique, characterized by a distinct temporal dependency that significantly influences its healing efficacy. The healing effect exhibits a pronounced sensitivity to the timing of its application, with a well-defined window of optimal effectiveness. This temporal window is delineated by three critical time points, which are specified in the effect field.

The first value represents the initiation time, marking the beginning of the technique's healing efficacy. The second value denotes the peak time, corresponding to the moment of maximum healing potential. The third and final value signifies the termination time, beyond which the technique's effectiveness begins to wane, ultimately leading to failure if applied outside of this designated time frame.

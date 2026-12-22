---
title: Tooth for Tooth
txmn_id: 242
blurb: The user bares their fangs, taking pain to give it back.
completed:
- Complete
category:
- Melee
type_1:
- Fire
sub_elements:
- Normal
family:
- Reserved
speed: Normal
accuracy: 1.0
effects:
- type: prop_damage
  parameters:
  - own_monster
  - '0.5'
- type: prop_damage
  parameters:
  - enemy_monster
  - '0.5'
target:
  enemy_monster: true
  enemy_team: false
  enemy_trainer: false
  own_monster: false
  own_team: false
  own_trainer: false
recharge: 3
tags:
- Reserved
sort: damage
sources:
- Sanglorian
contributors:
- Jaskrendix
- Sanglorian
wiki_title: Tooth for Tooth
---

A reserved technique for the <a href="Agnite" class="wikilink" title="Agnite">Agnite</a> family, which does damage to user and target. Both the user and the target take damage equal to half the user's maximum HP.

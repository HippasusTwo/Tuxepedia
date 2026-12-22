---
title: Revenge
txmn_id: 32
positive_or_negative: Positive
response_to_positive_condition: Replace
response_to_negative_condition: Replace
text_when_gained: When attacked, NAME will take revenge.
effects:
- type: revenge
sort: meta
contributors:
- Jaskrendix
- Sanglorian
wiki_title: Revenge
---

If the monster with this condition is hit with an attack, its attacker takes that much damage and then the monster with this condition heals that much damage.

## In the game's code

Applies the "revenge" status effect.

This effect causes the host monster to retaliate when attacked:

- The attacker takes damage equal to the damage they inflicted.
- The host heals for the same amount of damage dealt in the previous turn.
- The effect is triggered only once, after which it is removed.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/revenge.py` (GPL-3.0).*

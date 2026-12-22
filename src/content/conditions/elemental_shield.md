---
title: Elemental Shield
txmn_id: 28
positive_or_negative: Positive
response_to_positive_condition: Replace
response_to_negative_condition: Replace
text_when_gained: NAME puts up a flame shield.
text_when_triggered: "ATTACKER is hurt by NAME's shield!"
effects:
- type: elemental_shield
  parameters:
  - '16'
  - special
sort: meta
contributors:
- Jaskrendix
- Sanglorian
wiki_title: Elemental Shield
---

Each time an opponent hits you with a Special technique, they take 1/16 your maximum hit points in damage.

## In the game's code

Applies the "elemental shield" status to a monster.

This effect reflects damage back to the attacker whenever the host is hit
by a qualifying Special move. The reflected damage is equal to the host's
maximum HP divided by the specified divisor.

**Parameters**

- `divisor`: The divisor used to calculate reflected damage.
- `ranges`: A colon-separated string of move ranges that trigger the effect
  (e.g. `"short:long"`).

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/elemental_shield.py` (GPL-3.0).*

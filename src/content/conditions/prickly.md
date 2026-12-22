---
title: Prickly
txmn_id: 29
positive_or_negative: Positive
response_to_positive_condition: Replace
response_to_negative_condition: Replace
text_when_gained: NAME is harmful to make contact with.
text_when_triggered: "ATTACKER is hurt by NAME's prickles!"
effects:
- type: prickly
  parameters:
  - '8'
  - touch:melee
sort: meta
contributors:
- Jaskrendix
- Sanglorian
wiki_title: Prickly
---

Each time you are hit by a melee or touch move, the attacker takes 1/8th your maximum HP in damage.

## In the game's code

Applies the "prickly" status effect.

This effect causes attackers to take damage whenever they hit the host
monster with a physical move. The damage dealt is equal to the host's
maximum HP divided by the specified divisor. Only moves within the
defined ranges trigger the effect.

**Parameters**

- `divisor`: Integer value used to calculate the damage.
    - Damage is calculated as `host.hp // divisor`.
- `ranges`: Colon-separated string of move ranges that trigger the effect
  (e.g., `melee:ranged`).

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/prickly.py` (GPL-3.0).*

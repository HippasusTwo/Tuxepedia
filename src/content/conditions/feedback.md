---
title: Feedback
txmn_id: 30
positive_or_negative: Positive
response_to_positive_condition: Replace
response_to_negative_condition: Replace
text_when_gained: NAME is turning ranged attacks back on the attacker.
effects:
- type: feedback
  parameters:
  - '8'
  - ranged:reach
sort: meta
contributors:
- Jaskrendix
- Sanglorian
anonymous_edits: 1
wiki_title: Feedback
---

Each time you are hit by a ranged or reach move, the attacker takes 1/8th your maximum HP in damage.

## In the game's code

Applies the "feedback" status to a monster.

This effect reflects damage back to the attacker whenever the host is hit
by a qualifying Special move. The reflected damage is equal to the host's
maximum HP divided by the specified divisor.

**Parameters**

- `divisor`: The divisor used to calculate reflected damage.
- `ranges`: A colon-separated string of move ranges that trigger the effect
  (e.g. `"short:long"`).

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/feedback.py` (GPL-3.0).*

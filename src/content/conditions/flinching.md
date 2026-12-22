---
title: Flinching
txmn_id: 25
positive_or_negative: Negative
response_to_positive_condition: Replace
response_to_negative_condition: Replace
text_when_gained: NAME flinches and may not act.
effects:
- type: flinching
  parameters:
  - '0.5'
sort: meta
contributors:
- Jaskrendix
- Sanglorian
wiki_title: Flinching
---

50% chance to miss your next turn. If you do miss your next turn, this condition ends.

## In the game's code

Applies the "flinching" status to a monster.

This effect represents hesitation or recoil, giving the monster a chance
to miss its next turn. If the monster misses its turn due to flinching,
the status is cleared.

**Parameters**

- `chance`: The probability of flinching occurring (float between 0 and 1).

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/flinching.py` (GPL-3.0).*

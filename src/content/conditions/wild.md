---
title: Wild
txmn_id: 26
positive_or_negative: Negative
response_to_positive_condition: Replace
response_to_negative_condition: Replace
text_when_gained: NAME has gone wild.
end_of_round_text: NAME is still wild.
effects:
- type: wild
  parameters:
  - '0.25'
  - '8'
sort: meta
contributors:
- Jaskrendix
- Sanglorian
wiki_title: Wild
---

1/4 chance each turn that instead of using the chosen technique, you take 1/8 your maximum HP in unmodified damage.

## In the game's code

Applies the "wild" status to a monster.

This effect introduces reckless behavior: each turn there is a chance
that the monster will skip its chosen technique and instead take damage
equal to a fraction of its maximum HP.

**Parameters**

- `chance`: The probability of getting the penalty (float between 0 and 1).
- `divisor`: The divisor used to calculate self-inflicted damage
  (e.g. 8 for one-eighth of max HP).

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/wild.py` (GPL-3.0).*

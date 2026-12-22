---
title: Charmed
txmn_id: 35
positive_or_negative: Negative
response_to_positive_condition: Replace
response_to_negative_condition: Replace
text_when_gained: NAME is charmed and might hesitate to act.
effects:
- type: charmed
  parameters:
  - '0.5'
sort: meta
contributors:
- Jaskrendix
- Sanglorian
wiki_title: Charmed
---

50% chance of failing if they target an opponent.

## In the game's code

Applies the "charmed" status to a monster.

This effect introduces a chance for the monster's action to fail if it
targets an opponent. By default, there is a 50% chance of failure, but
the probability can be configured.

**Parameters**

- `chance`: The probability of resisting the charm effect (between 0 and 1).
  Higher values reduce the likelihood of failure.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/charmed.py` (GPL-3.0).*

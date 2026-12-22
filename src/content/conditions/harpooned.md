---
title: Harpooned
txmn_id: 27
positive_or_negative: Negative
response_to_positive_condition: Replace
response_to_negative_condition: Replace
text_when_gained: NAME risks injury if it backs away.
text_when_triggered: "NAME is hurt by the harpoon!"
effects:
- type: harpooned
  parameters:
  - '8'
sort: meta
contributors:
- Jaskrendix
- Sanglorian
wiki_title: Harpooned
---

If the affected monster swaps out, it takes damage equal to 1/8th of its maximum HP.

## In the game's code

Applies the "harpooned" status to a monster.

This effect causes the affected monster to take damage when it is swapped
out of battle. The damage is calculated as the monster's maximum HP divided
by the specified divisor. If the monster faints as a result, its HP is set
to zero.

**Parameters**

- `divisor`: The divisor used to calculate swap-out damage (e.g. 8 for
  one-eighth of max HP).

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/harpooned.py` (GPL-3.0).*

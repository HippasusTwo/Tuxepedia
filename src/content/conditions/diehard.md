---
title: Diehard
txmn_id: 4
positive_or_negative: Positive
response_to_positive_condition: Replace
response_to_negative_condition: Replace
replacement_conditions:
- After used to set HP to 1
- remove
text_when_gained: NAME will keep fighting.
effects:
- type: diehard
  parameters:
  - '1'
sort: meta
contributors:
- Sanglorian
wiki_title: Diehard
---

When HP would fall below 1, set it to 1, remove this condition and print "X fights through the pain." A monster that is already on exactly 1 HP cannot gain the Diehard condition.

## In the game's code

Applies the "diehard" status to a monster.

This effect prevents a monster from fainting by keeping its HP at 1 when
it would otherwise drop below that threshold. The status is then removed,
and a combat message is displayed.

**Parameters**

- `hp`: The minimum HP value to enforce (typically `1`).

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/diehard.py` (GPL-3.0).*

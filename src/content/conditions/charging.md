---
title: Charging
txmn_id: 8
positive_or_negative: Positive
response_to_positive_condition: Block
response_to_negative_condition: Block
response_to_technique_use: Charged Up
response_to_item_use: Charged Up
text_when_gained: NAME is charging power.
effects:
- type: charging
sort: meta
contributors:
- Sanglorian
wiki_title: Charging
---

Only role is to delay Charged Up.

## In the game's code

Applies the "charging" status to a monster.

This effect clears existing statuses and, depending on the phase, applies
a follow-up status when the monster uses a technique or an item.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/charging.py` (GPL-3.0).*

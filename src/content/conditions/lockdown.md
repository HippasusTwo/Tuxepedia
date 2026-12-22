---
title: Lockdown
txmn_id: 23
positive_or_negative: Negative
response_to_positive_condition: Replace
response_to_negative_condition: Replace
response_to_item_use: Items cannot be used on NAME while it is locked down.
text_when_gained: Items will not affect NAME.
effects:
- type: lockdown
sort: meta
contributors:
- Jaskrendix
- Sanglorian
wiki_title: Lockdown
---

Cannot use items.

## In the game's code

Applies the "lockdown" status effect.

This effect restricts the target monster's ability to use items during
combat. When triggered, it generates a translated message indicating
that the target is under lockdown.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/lockdown.py` (GPL-3.0).*

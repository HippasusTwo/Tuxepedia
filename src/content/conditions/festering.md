---
title: Festering
txmn_id: 20
positive_or_negative: Negative
response_to_positive_condition: Remove
response_to_negative_condition: Replace
text_when_gained: NAME's wounds fester.
effects:
- type: festering
sort: meta
contributors:
- Sanglorian
wiki_title: Festering
---

Cannot heal damage.

## In the game's code

Applies the "festering" status to a monster.

This effect represents a lingering condition that can be applied during
combat. Once triggered, the status is considered active and reported as
successful.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/festering.py` (GPL-3.0).*

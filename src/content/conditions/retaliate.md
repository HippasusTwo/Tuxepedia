---
title: Retaliate
txmn_id: 31
positive_or_negative: Positive
response_to_positive_condition: Replace
response_to_negative_condition: Replace
text_when_gained: NAME will retaliate on its next attack.
effects:
- type: retaliate
sort: meta
contributors:
- Jaskrendix
- Sanglorian
wiki_title: Retaliate
---

Track damage the user takes since gaining this condition. Their next attack does that much extra damage.

## In the game's code

Applies the "retaliate" status effect.

This effect causes the host monster to retaliate against attackers by
accumulating damage taken between entering the retaliate state and the
next time the host deals damage. The accumulated damage is then added
to the host's next attack, dealing additional damage to the attacker.
After the retaliatory strike, the accumulated damage is reset.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/retaliate.py` (GPL-3.0).*

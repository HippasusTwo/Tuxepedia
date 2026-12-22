---
title: Nodding Off
txmn_id: 6
positive_or_negative: Negative
response_to_positive_condition: Replace
response_to_negative_condition: Replace
text_when_gained: NAME is nodding off to sleep.
end_of_round_text: NAME is asleep.
effects:
- type: noddingoff
  parameters:
  - '0.5'
sort: meta
duration: 5
contributors:
- Jaskrendix
- Sanglorian
wiki_title: Nodding Off
---

It can last up to 5 turns, and always at least one. Each turn the monster can wake up if a random value \> 0.5. While sleeping technique is not used. When waking up it shows: NAME wakes up!

Originally there were 2 separate conditions. Dozing (falling asleep) and nodding off (waking up). Both have been merged.

## In the game's code

Applies the "noddingoff" status effect.

This effect simulates a monster falling asleep in battle. Sleep lasts
for at least one turn, has a chance to end after each turn, and will
always end after five turns if not resolved earlier.

**Parameters**

- `chance`: Float value representing the probability of remaining asleep
  each turn (e.g., `0.5` for 50%).

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/noddingoff.py` (GPL-3.0).*

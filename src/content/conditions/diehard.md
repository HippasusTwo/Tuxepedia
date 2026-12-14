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
sprites:
  main-sprite-16px: /files/Diehard 2.png
  main-sprite-9px: /files/Diehard-small.png
contributors:
- Sanglorian
wiki_title: Diehard
---

When HP would fall below 1, set it to 1, remove this condition and print "X fights through the pain." A monster that is already on exactly 1 HP cannot gain the Diehard condition.

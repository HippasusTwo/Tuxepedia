---
title: Tuxeball
item_category:
- Capture Item
cost: 100
usable_in:
- combat
description: Captures a monster.
consumable: true
spyder_campaign: Found in City Park (two boxes); given in bulk at the Cotton Scoop as part of the game intro; sold at Paper and Cotton Scoop
effects:
- type: capture
capture_device:
  specific_capdev_modifier: 1.0
conditions:
- type: wild_monster
  operator: is
- type: base
  parameters:
  - species
  - '!threat'
  operator: is
sort: utility
behaviors:
  throwable: true
  resellable: true
sources:
- Josepharaoh99
- Tamashihoshi
source_explanation: Art by josepharaoh99. Main sprite and icons by tamashihoshi.
contributors:
- Jaskrendix
- Sanglorian
wiki_title: Tuxeball
---

Formerly called a **Capture Device**.

In-game sprites:

<figure>
<img src="/files/Party%20icon.gif" title="Party_icon.gif" />
<figcaption>Party_icon.gif</figcaption>
</figure>

Old in-game sprites:

<figure>
<img src="/files/Old%20party%20icon.gif" title="Old_party_icon.gif" />
<figcaption>Old_party_icon.gif</figcaption>
</figure>

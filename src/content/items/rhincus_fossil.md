---
title: Rhincus Fossil
item_category:
- Story Item
monsters:
- rhincus
usable_in:
- world
description: It looks like the skull of a toothed bird, but it's hard as stone.
consumable: true
key_item: true
spyder_campaign: Found in Greenwash and the Tunnel Below (boxes); bring to the De-Fossilator in Greenwash to revive a Rhincus, or use directly to evolve Vivipere into Vividactil
effects:
- type: evolve
conditions:
- type: can_evolve
  operator: is
- type: has_path
  parameters:
  - rhincus_fossil
  operator: is
sort: utility
behaviors:
  show_dialog_on_success: false
sources:
- Sanglorian
- Redshrike
source_explanation: Sprite adapted by Sanglorian from a sprite by Redstrike.
contributors:
- Jaskrendix
- Sanglorian
wiki_title: Rhincus Fossil
---

Turns into <a href="Rhincus" class="wikilink" title="Rhincus">Rhincus</a>.

<a href="Category:Fossil" class="wikilink" title="Category:Fossil">Category:Fossil</a>

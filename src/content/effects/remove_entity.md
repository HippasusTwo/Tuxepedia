---
title: Remove Entity
---

## In the game's code

Applies the "remove_entity" effect to an item.

This effect removes a nearby NPC from the map if the player is facing
them, and records the removal by setting a game variable with the NPC's
slug. It is typically used for scripted events where interacting with
an NPC causes them to disappear.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/remove_entity.py` (GPL-3.0).*

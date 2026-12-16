---
title: Sacrifice
for_techniques: true
---

`sacrifice x` The user loses all of their HP, and the target takes damage equal to the user's HP loss \* x. <a href="Undertaker" class="wikilink" title="Undertaker">Undertaker</a> spends all of the user’s current HP to do that much damage; <a href="Implosion" class="wikilink" title="Implosion">Implosion</a> does the same.

## In the game's code

Applies the "sacrifice" effect to a technique.

This effect causes the user monster to faint by sacrificing its current
HP. The amount of HP sacrificed is also dealt as damage to the target.
The multiplier determines what fraction of the user's current HP is
converted into damage.

**Parameters**

- `multiplier`: Float value between 0 and 1 representing the fraction
  of the user's current HP to sacrifice.
    - `1.0` → sacrifices all current HP.
    - `0.5` → sacrifices half of current HP.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/sacrifice.py` (GPL-3.0).*

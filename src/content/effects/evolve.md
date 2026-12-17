---
title: Evolve
contributors:
- Jaskrendix
wiki_title: Evolve
---

Evolves the target.

## In the game's code

Evolves the target monster into a new form based on item parameters.

This effect checks the target's available evolutions and determines whether
the triggering item can cause an evolution. If multiple valid evolutions
exist, one is selected randomly according to weighted probabilities.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/evolve.py` (GPL-3.0).*

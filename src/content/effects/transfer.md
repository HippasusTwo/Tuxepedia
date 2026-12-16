---
title: Transfer
for_techniques: true
---

`transfer x, y` If the user has the specified condition (x), the target gets the condition instead (or the other way round, if y is `target_to_user`). <a href="Suck_Poison" class="wikilink" title="Suck Poison">Suck Poison</a> transfers <a href="Poisoned" class="wikilink" title="Poisoned">Poisoned</a>, and is the only technique with this effect so far.

## In the game's code

Applies the "transfer" effect to a technique.

This effect moves a specified condition (status) from one entity to
another. The direction of transfer is controlled by the `direction`
attribute, which determines whether the condition is passed from the
user to the target or vice versa. Once transferred, the condition is
removed from the source entity.

**Parameters**

- `condition`: String name of the condition to transfer.
- `direction`: String specifying the transfer direction.
    - `user_to_target` → transfers condition from the user to the target.
    - `target_to_user` → transfers condition from the target to the user.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/transfer.py` (GPL-3.0).*

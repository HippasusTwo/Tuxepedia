---
title: Techniques
section: techniques
subsection: mechanics
contributors:
- Sanglorian
wiki_title: Techniques
---

*This page describes the game mechanics of techniques. <a href=":Category:Technique" class="wikilink" title=":Category:Technique">:Category:Technique</a> is the list of techniques that have been designed and <a href="Creating_Techniques" class="wikilink" title="Creating Techniques">Creating Techniques</a> is the guide to making your own techniques.*

Techniques are discrete attacks, blocks, tricks and other manoeuvres that tuxemon perform in combat.

Each tuxemon knows between one and four techniques at any one time, but which techniques they know can change. A monster can also re-learn techniques from earlier levels, by visiting the <a href="Dojo_of_the_Elements" class="wikilink" title="Dojo of the Elements">Dojo of the Elements</a>.

### Acquisition

Each tuxemon learns techniques at certain levels according to their species (so all <a href="Rockitten" class="wikilink" title="Rockitten">Rockitten</a> have the opportunity to learn <a href="Ram" class="wikilink" title="Ram">Ram</a> at level 4 and <a href="Mudslide" class="wikilink" title="Mudslide">Mudslide</a> at level 7, for example.)

A tuxemon can also learn techniques through other ways, most notably by having a technique teaching <a href="Item" class="wikilink" title="Item">Item</a> used on them.

### Accuracy and Potency

Accuracy (0 to 100): Accuracy is the chance of the technique succeeding.

Potency (0 to 100; only for technqiues with a User or Target Condition, or both): Potency is the chance of the conditions being applied.

User Condition: The condition that the user receives (if Potency is successful)

Target Condition: The condition that the target receives (if Potency is successful)

### Recharge

Each technique has a "Recharge" value, which is how frequently it can be used. A value of 1 means it can be used again the next turn. A value of 2 or more means the user must wait that many turns to use it again.

### Elements

Most techniques have a single <a href="Type" class="wikilink" title="Types">Types</a>, drawn from the same types as tuxemon (so there are <a href="Earth" class="wikilink" title="Earth">Earth</a> tuxemon and <a href="Earth" class="wikilink" title="Earth">Earth</a> techniques, for example.)

A few rare techniques have two types.

A technique's type is usually only relevant to affect the damage it does, so while techniques that do not do damage still have types, this is for thematic purposes only.

## Range, Power and Damage

### Range

- **Special:** Any technique that does not involve an attack
- **Melee:** Multiply damage by User Melee and divide it by Target Armor
- **Ranged:** Multiply damage by User Ranged and divide it by Target Dodge
- **Touch:** Multiply damage by User Melee and divide it by Target Dodge
- **Reach:** Multiply damage by User Ranged and divide it by Target Armor
- **Reliable:** Multiply damage by 1

### Power and Damage

Multiply damage by the technique's Power.

A damaging technique does damage based on the below formula:

`   (User Melee or Ranged/Target Armor or Dodge OR 1 if Reliable) * (7 + User Level) * Technique Power * Weakness or Resistance Multiplier`

### Targeting

A technique can target the user, a single enemy, the user and their ally (in a double battle), both enemies (in a double battle) or all members of either player's team (including those still in their Tuxeball).

An attack targeting both enemies in a double battle has its damage reduced to 75% of what it would be if there were only a single enemy.

### Effects

- `areas` Do damage to all enemy creatures currently in the battle. In other words, this effect makes no difference in a one-on-one battle but damages both enemies in a two-on-two battle. <a href="Firestorm" class="wikilink" title="Firestorm">Firestorm</a>, for example.
- `cooldown x` Increases or decreases the recharge time for x's techniques (with x being own monster, enemy monster or both). Can indicate which types of technique are \*not\* affected, so for example <a href="Pouch" class="wikilink" title="Pouch">Pouch</a> reduces the user's recharge time for non-damaging techniques. Currently <a href="Pouch" class="wikilink" title="Pouch">Pouch</a> is unique in using this effect.
- `disappear x` The user disappears for a turn (not able to be targeted by attacks), and then returns to use technique "x". For example, <a href="Oven" class="wikilink" title="Oven">Oven</a> causes the user to disappear for a turn and then use <a href="Fire_Ball" class="wikilink" title="Fire Ball">Fire Ball</a> on their return. <a href="Burrow_Blast" class="wikilink" title="Burrow Blast">Burrow Blast</a> does the same but with <a href="Strike" class="wikilink" title="Strike">Strike</a>. `appear` is the matching effect that ends the disappear effect.
- `empty` The technique does nothing, by design. <a href="Wiggle" class="wikilink" title="Wiggle">Wiggle</a> is the only example so far.
- `foresight x` The technique is reused x turns later, with Power x. *(No such examples yet.)*
- `heal x, y` Heal x by y damage, if y is a number (say, 20 or 50). If y is a fraction, heal x by (y \* target's maximum HP). *(No such examples yet, except among items.)*
- `healing` Heal the user an amount equal to (the technique's "healing power" value \* (7 + user's level)). For example, <a href="Gourmet" class="wikilink" title="Gourmet">Gourmet</a> has healing power 3.
- `life_share` Shares the current HP amounts of the two monsters. The direction of the sharing is determined by the \`direction\` attribute, which can be either "user_to_target" or "target_to_user". The method of the sharing is determined by the \`method\` attribute, which can be either "weighted", "geometric" or "simple". *(No such examples yet.)*
- `life_swap` Swaps the current HP amounts of the two monsters. The user receives the target's HP (up to the user's max HP), and the target receives the user's HP (up to the target's max HP). *(No such examples yet.)*
- `money` On a hit, gain dollars equal to the HP damage done. On a miss, user loses HP equal to the damage that would have been done. <a href="Gold_Digger" class="wikilink" title="Gold Digger">Gold Digger</a> is currently the only technique to use this effect.
- `move_type x` The element of the move changes to match the element of x, which is either the user or the target. *(No such examples yet.)*
- `multiattack x` Make a number of attacks equal to x. For example, <a href="Leaf_Barrage" class="wikilink" title="Leaf Barrage">Leaf Barrage</a> attempts two hits.
- `photogenesis x, y, z` Heals the user based on time of day. The entry specifies the start hour (x), peak hour (y, when healing is greatest) and end hour (z). Healing is skipped if the user is indoors, the technique misses, or the user is at full health. <a href="Solar_Synthesis" class="wikilink" title="Solar Synthesis">Solar Synthesis</a> heals the user via `photogenesis 6,12,18`.
- `prop_damage x, y` Do damage to x, an amount equal to (y \* the target's maximum HP). <a href="Panjandrum" class="wikilink" title="Panjandrum">Panjandrum</a> deals 25% of the target’s max HP. <a href="Tooth_for_Tooth" class="wikilink" title="Tooth for Tooth">Tooth for Tooth</a> does proportional damage to both user and target.
- `prop_healing x, y` Heal x an amount equal to (y \* the user's maximum HP). <a href="Blossom" class="wikilink" title="Blossom">Blossom</a> heals its user for 20% of max HP after damaging the foe.
- `remove x, y` Remove y condition from x (own monster, enemy monster or both). Can indicate a single condition or multiple, or use "positive", "negative" or "all". <a href="Feint" class="wikilink" title="Feint">Feint</a> removes positive conditions from the enemy.
- `reverse x` Change x's element back to its original element after it has been switched. X can be the player's monster, the opponent's monster, both, etc. <a href="Neutralize" class="wikilink" title="Neutralize">Neutralize</a> reverses type changes for every creature on the field, if they have been `switch`ed, and is currently the only technique to use the reverse effect.
- `sacrifice x` The user loses all of their HP, and the target takes damage equal to the user's HP loss \* x. <a href="Undertaker" class="wikilink" title="Undertaker">Undertaker</a> spends all of the user’s current HP to do that much damage; currently the only technique to use this effect.
- `scope` The opponent's stats are revealed. <a href="Scope" class="wikilink" title="Scope">Scope</a> is the archetypal (and to date only) example.
- `splash x` If the attack misses, do damage divided by x (always 8 in the conditions implemented so far). <a href="Surf" class="wikilink" title="Surf">Surf</a> is such an example.
- `step_damage x, y, z` Do damage based on the number of <a href="Steps" class="wikilink" title="Steps">Steps</a> that the user has taken. *(No such examples yet.)*
- `step_healing x, y, z` Do damage based on the number of <a href="Steps" class="wikilink" title="Steps">Steps</a> that the user has taken. *(No such examples yet.)*
- `switch x, y` Changes x's element to y, which can be a specific element or random. X can be the player's monster, the opponent's monster, both, etc. For example, <a href="Ants" class="wikilink" title="Ants">Ants</a> changes the opponent's element to Earth while <a href="Chameleon" class="wikilink" title="Chameleon">Chameleon</a> changes the user's element to Wood. If a monster has two elements, both are replaced by the new element.
- `transfer x` If the user has the specified condition (x), the target gets the condition instead. <a href="Suck_Poison" class="wikilink" title="Suck Poison">Suck Poison</a> transfers <a href="Poisoned" class="wikilink" title="Poisoned">Poisoned</a>, and is the only technique with this effect so far.

(Damage is technically an effect too, but is omitted from this list since it is discussed above.)

# Related links

- <a href="Other_technique_ideas" class="wikilink" title="Other technique ideas">Other technique ideas</a>
- <a href="Technique_design_space" class="wikilink" title="Technique design space">Technique design space</a>

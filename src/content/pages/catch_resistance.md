---
title: Catch Resistance
section: rules
subsection: capturing
---

Every monster has a Catch Resistance range: a lower and an upper number (`lower_catch_resistance` and `upper_catch_resistance` in the game's files). On each capture attempt, the game picks a random number between the two and multiplies the shake_check by it (see the [capture formula](../capturing/)). The same number is used for all four shakes of that attempt.

A number above 1 makes the capture easier and one below 1 makes it harder. Because the capture has to pass four shakes, a small change adds up: a monster that rolls ×1.10 is about 46% more likely to be caught than one that rolls ×1.00.

When Catch Resistance was introduced (2021), the ranges followed the monster's stage: Basic 0.95–1.25, Stage 1 0.90–1.15, Stage 2 0.85–1.10 and rare monsters 0.80–1.05, with 0.95–1.05 for most standalone monsters. Many monsters added since don't follow that pattern.

See also its [Catch Rate](../catch_rate/).

<x-ask query="catch_resistances"></x-ask>

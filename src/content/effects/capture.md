---
title: Capture
contributors:
- Jaskrendix
wiki_title: Capture
---

Attempts to capture the target.

## In the game's code

Attempts to capture a target monster using a capture device.

This effect calculates capture probability based on the target's status
and the capture device modifier. It performs a shake check, determines
the number of shakes, and applies capture effects if successful.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/capture.py` (GPL-3.0).*

---
title: Capture Combined
---

## In the game's code

Attempts to capture a target monster using a capture device.

This effect combines multiple modifiers (status and tuxeball type) to
determine capture success. It performs a shake check, calculates the
number of shakes, and applies capture effects if successful.

**Parameters**

- `category`: The capture category (used for device classification).
- `label`: The capture device label (e.g. `xero`, `omni`).
- `lower_bound`: Lower bound modifier applied when type conditions are met.
- `upper_bound`: Upper bound modifier applied when type conditions are met.

*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, `tuxemon/core/effects/capture_combined.py` (GPL-3.0).*

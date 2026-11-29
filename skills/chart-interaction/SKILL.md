---
name: chart-interaction
description: Manage zoom, pan, reset and independent axis ranges for each chart mode. Use to keep viewport state consistent across chart views and adapter changes.
---

# Chart interaction

Separate a mode's data domain from its active viewport. Bound pan and zoom to the data domain, keep a minimum visible interval, and accept the cursor data coordinate as a zoom anchor. Persist the viewport per mode and reset only the currently visible mode. A pointer, keyboard or chart-library adapter should call the same state methods. Keep an explicit reset control even when a double-click resets the chart.

Use [the reference viewport module](scripts/viewport.mjs). Run `node --test scripts/viewport.test.mjs` from this folder. The test covers centered zoom, clamping at a data boundary, reset, and restoring a second mode's independent viewport. The module owns a single numeric axis. Apply the equivalent constraints per axis before wiring a chart library.

---
name: design-theme-auth
description: Render a theme-aware login screen and private application header while using an existing verified session gate.
---

Determine the theme early using the user's allowed preference or system setting. Use the same palette in the login and signed-in views. Render a login prompt when the existing server session is absent. Obtain the identity only through the trusted authentication adapter. Verify both access states and both color themes.

Run `python scripts/screen.py --demo` for the offline render checks. Use [the rendered page example](scripts/screen.py) with your existing login and session adapter.

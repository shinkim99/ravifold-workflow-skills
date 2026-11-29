---
name: theme-logo-consistency
description: Keep a user's theme selection across reloads and show a readable name when the logo image fails. Use for light/dark application headers and offline assets.
---

# Theme selection and logo fallback

Resolve explicit preference before painting, with the system preference as the initial default. Set `data-theme` before styles render. Use one source of truth for logo foreground and surrounding text. If the image fails, display a label with an accessible name. Listen for the error and handle images whose load completed before the listener was installed.

Open [the demo](references/demo.html) to test theme switching and the persistent text fallback. The example intentionally points to an absent image. It uses local storage when available. If storage is denied, the in-page toggle remains available and theme choice can reset at reload.

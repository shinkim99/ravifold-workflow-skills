---
name: brand-asset-embedding
description: Embed a placeholder or owned logo that adapts to light and dark themes using currentColor, SVG media rules, or an explicit image pair.
---

# Theme-aware brand assets

Use an inline SVG with `currentColor` when the logo must follow the app's foreground token. For a standalone SVG image, use an embedded `prefers-color-scheme` media rule when the host only follows the system theme. Use separate light and dark images with a theme observer when a bitmap must follow the app's explicit override. Always include an accessible name. Confirm legibility and sizing in both themes.

- [Inline SVG example](scripts/logo-inline.html) follows inherited color.
- [Self-adapting SVG example](scripts/logo-selfadaptive.svg) uses a media rule.
- [Image observer](scripts/logo-swap.js) selects the image from the app theme.
- [Layout CSS](scripts/brand.css) and [light-dark CSS example](scripts/brand-lightdark.css) use theme-aware color.

Open the [local demo](references/demo.html) in a browser and switch theme. Compare the computed foreground of the inline mark against the text around it. The documented assets are geometric placeholders.

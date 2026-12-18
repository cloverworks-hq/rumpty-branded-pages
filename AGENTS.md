# Rumpty Cloud branded pages

Read `README.md` first. It lists every page, when the edge serves it, and the wake page's rules.

This repository is public. Never commit secrets, internal hostnames, customer data or private source code.

## Pages

- One self-contained file per page in `pages/`: inline CSS, inline JavaScript, an inline SVG or data-URI favicon. The only outside request allowed is Google Fonts, and every font stack falls back to system fonts.
- Follow the design system at https://rumptycloud.com/brand. Where it and this file disagree, the design system wins: update this file to match.
- Colours: background `#0f0f0f` dark and `#fafafa` light, text `#fafafa` and `#0a0a0a`, muted `#a1a1a1` and `#5c5c5c`, focus ring `#737373` and `#a1a1a1`. Logo pieces: sky `#6abdea`, leaf `#67c192`, clay `#f26b32`, cream `#f0e9d7` dark and `#e4dcc6` light. Fonts: Host Grotesk for headlines at weight 450, Inter for text.
- Logo pieces are 40px with a 16px gap and 8px corners. Buttons are pills, 36px tall with 16px side padding and 14px Inter at weight 500. A primary button is filled with the text colour and drops to 88% on hover. Keyboard focus shows a 3px ring in the focus colour at 50%.
- Lay a page out as the logo's four pieces, a headline, one line of text, then actions if it has any. Keep copy short and plain.
- Define colours as variables on `:root` and switch them with `prefers-color-scheme`. Work at phone width with a 16px side gutter and no sideways scroll.
- Animate only with `prefers-reduced-motion: no-preference`. With reduced motion, the page stays still and still makes sense.
- Never edit the block between `keyframes:start` and `keyframes:end` in `pages/wake.html` by hand. Change `scripts/hop_keyframes.py` and run it.
- Don't change the wake page's script, the `data-rumpty-wake` marker or the probe address. The edge depends on them.

## Emails

- Keep each template's file name, its `{{...}}` fields and its `{{template ...}}` calls.
- Use table layout and inline styles, with no JavaScript. Test that each email still reads in Gmail, Apple Mail and Outlook, in light and dark.

## Checking your work

Open each changed page in a browser, at phone and desktop width, in light and dark, and with reduced motion on. Open the wake page with `?preview` so it doesn't reload.

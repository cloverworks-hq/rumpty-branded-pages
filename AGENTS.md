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

- Keep each template's file name and the `{{...}}` fields the backend passes it. Keep `<div data-rumpty-unsubscribe></div>` in `email_footer`: the backend swaps it for the unsubscribe link that optional emails must carry. `{{template ...}}` calls can change, as long as `partials.html` still defines every partial anything calls.
- Don't brand an email by department: no "Support" or "Billing" eyebrow. The subject line and headline already say what it is.
- Write the body as a letter in the text colour, straight under the logo: greeting, message, the shared sign-off, then the button. Muted grey is for labels and the footer.
- Put labelled facts (amounts, IDs, times) in a grey box between `email_details_start` and `email_details_end`, one row each: label on the left, value on the right. IDs and machine strings are Geist Mono.
- No headline by default: the subject line already says what the email is, and a headline would repeat it in the inbox preview. Add one only when the email warns about something or is long enough to need a title to scan.
- Templates live in `emails/` under the backend's file names, with the shared pieces in `partials.html`. The backend renders them with Go's `html/template`, so keep to what it can run: no functions, no new fields.
- Use table layout and inline styles, with no JavaScript. Light is the default. Dark comes from the `r-*` classes in `email_styles`, which only clients that honour `prefers-color-scheme` apply.
- The logo pieces are one image, `https://rumptycloud.com/email/pieces.png`, served from the marketing site's `public/email/`. Gmail strips SVG and ignores `transform`, so the diamond can't be drawn in HTML.
- Give each email a sample in `emails/samples/<name>.json` with real-length values, then run `go run scripts/preview_emails.go` and open `emails/preview/`.
- Test that each email still reads in Gmail, Apple Mail and Outlook, in light and dark.

## Checking your work

Open each changed page in a browser, at phone and desktop width, in light and dark, and with reduced motion on. Open the wake page with `?preview` so it doesn't reload.

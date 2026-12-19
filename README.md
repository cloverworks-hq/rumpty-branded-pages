# Rumpty Cloud branded pages

Pages the Rumpty Cloud edge shows in place of a customer's app, and the emails the platform sends.

## Pages

Each page is one self-contained HTML file in `pages/`, with inline CSS, an inline favicon and inline JavaScript. The only outside request is for Google Fonts, and each page falls back to system fonts without them. The edge should build each file into itself rather than fetch it when a request comes in, so the pages work even when other services are down.

| File | Served when | Status |
| --- | --- | --- |
| `wake.html` | A sleeping app is starting. Reloads into the app once it answers. | 503 |
| `paused.html` | An app is paused and not serving traffic. | 503 |
| `not-found.html` | No app runs at the address. | 404 |
| `lb-no-targets.html` | A load balancer has no VMs behind it yet. | 503 |
| `vm-welcome.html` | A new VM's welcome server, holding port 8080 until the customer starts their own app. | 200 |

Every page follows the design system at https://rumptycloud.com/brand. The live pages still use the old design until the edge picks these up.

### The wake page

Keep `data-rumpty-wake` on `<html>` and the script at the end of `<body>`, or waking breaks. The script polls `/.well-known/rumpty-wake` every 500ms, backs off to at most 5s after 30s, and reloads once the app answers. Anything served without that marker counts as the app being up.

To watch it without the reloads, open it with `?preview` on the end of its address. Opening the file straight from disk also works.

The logo's four pieces jump over each other. Set `data-motion` on `.pieces` to pick how:

- `lap`: the front piece jumps each neighbour until it reaches the end, then the next front piece goes. This is the default.
- `shuffle`: random neighbours swap, sometimes the right-hand piece jumping back. The sequence is fixed, so every visit plays the same one.

The keyframes are generated. Edit the constants at the top of `scripts/hop_keyframes.py`, then run:

```sh
python3 scripts/hop_keyframes.py
```

It rewrites the block between the `keyframes:start` and `keyframes:end` comments in `pages/wake.html`.

## Emails

`emails/` holds the redesigned email templates, under the same file names as the backend's `pkg/templates/`, so they can be copied over as they are. `partials.html` holds the shared pieces every email uses. Every email changes when the partials do, so take the whole folder at once.

To see them rendered with sample data, install Go and run:

```sh
go run scripts/preview_emails.go
```

It renders each email the way the backend does, with the values in `emails/samples/`, and writes the results to `emails/preview/`.

To compare with the emails the backend sends today, pass the path to its templates. The old versions render with the same samples into `emails/preview/before/`:

```sh
go run scripts/preview_emails.go path/to/backend/pkg/templates
```

### Moving the emails to the backend

- Copy every `.html` file in `emails/` into the backend's `pkg/templates/`, replacing the old ones. Include `partials.html`: the templates call pieces from it that the old version doesn't define. Leave out `samples/` and `preview/`.
- The templates use only the fields the backend already passes. Some no longer show a field, which Go's `html/template` ignores, so the send code needs no changes to render them.
- Subjects and plain-text versions live in the backend's Go code, not here. They still have the old wording, so update each one to match its new template.
- The logo is one image, `https://rumptycloud.com/email/pieces.png`, served from the marketing site's `public/email/`. Keep that file in place, or every email loses its logo.
- Links to `rumptycloud.com` and `console.rumptycloud.com` are written out in full, so emails sent from staging point at production.

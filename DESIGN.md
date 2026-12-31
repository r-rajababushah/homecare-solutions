# HomeCare Solutions interface

The existing [site](https://homecaresolutions.store/) and supplied mobile screenshot
informed this layout. The public page's branding capture identified blue actions
and a light background; the stylesheet is the source of the tokens below.

- Colors: paper `#f8fafc`, ink `#1f1f1f`, muted text `#5f6368`,
  action blue `#0b57d0`, borders `#dadce0`.
- Type: system sans with Noto Sans Devanagari for Nepali.
- The service strip centers each card and updates the heading, issue links,
  guide link and WhatsApp message together. The floating dock provides contact
  actions and navigation.
- Keep service content and labels in the page markup, and shared behavior in
  `assets/js/main.js` and styles in `assets/css/style.css`.

## Publishing routes

English pages use `/slug`; Nepali pages use `/ne/slug`. Physical files retain
the `.html` extension for static hosting. `templates/routes.json` records
historical paths and `_redirects` preserves old links. The host must support
extensionless HTML URLs and the redirect rules.

Run `python3 templates/generate.py` after editing problem data or templates.
The generator publishes flat routes and refreshes the sitemap.

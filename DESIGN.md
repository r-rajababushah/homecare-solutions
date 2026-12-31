# HomeCare Solutions interface

The [public site](https://homecaresolutions.store/) was reviewed through its
page text and extracted branding. Its screenshot was unavailable for local
inspection. The local stylesheet and page markup define the implementation.

- Light surfaces use neutral `#f7f7f7`, `#f0f0f0` and white, with text
  `#212121`, borders `#dadada` and blue actions `#0b57d0`.
- Dark surfaces use `#212121` and `#303030`, with text `#e8e8e8` and links
  `#8ab4f8`. Both themes retain neutral page backgrounds.
- Google blue, red, yellow and green appear in the brand mark, selected home
  card and Services icon. Collections and issue links cycle through subtle
  tints with readable text colors. Red and yellow also mark errors and warnings.
  Green identifies WhatsApp. Roboto and Noto Sans Devanagari support both languages.
- The home showcase fits the viewport above the dock. Desktop cards select on
  hover and support mouse dragging, horizontal scrolling and arrow keys.
  Touch uses native scrolling and snaps to cards. The selection updates the
  heading, badge accent, issue links, guide link and WhatsApp message together.
- The floating Services panel contains a horizontal service list with language
  and appearance controls below it. The header's Areas link opens the area
  directory. Footer service links are text only.
- Keep shared behavior in `assets/js/main.js` and styles in
  `assets/css/style.css`. Preserve the corresponding controls in both templates.

## Publishing routes

English pages live in `pages/` and Nepali pages in `pages/ne/`. Links point
directly to HTML files so ordinary static servers can open them. Canonical URLs
use the extensionless paths supported by Cloudflare Pages.
`templates/routes.json` records historical paths and `_redirects` redirects
old addresses to the current pages.

Run `python3 templates/generate.py` after editing problem data or templates.
The generator publishes pages and refreshes the redirects and sitemap.

For local preview, run `python3 serve.py` and open `http://127.0.0.1:8000/`.

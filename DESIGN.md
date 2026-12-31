# HomeCare Solutions interface

The [public site](https://homecaresolutions.store/) was reviewed through its
page text and extracted branding. Its screenshot was unavailable for local
inspection. The local stylesheet and page markup define the implementation.

- Light surfaces use neutral `#f7f7f7`, `#f0f0f0` and white, with text
  `#212121`, borders `#dadada` and green actions `#137333`.
- Dark surfaces use `#212121` and `#303030`, with text `#e8e8e8` and links
  `#81c995`. Green marks actions, red indicates errors, and yellow marks warnings.
- Green, red and yellow accents appear on the brand mark, selected home card
  and Services icon. Roboto and Noto Sans Devanagari support English and Nepali.
- The home showcase fits the viewport above the dock. The service strip updates
  the heading, issue links, guide link and WhatsApp message together.
- Services and Areas use equal-height text cards in horizontally scrolling lists.
  Full-width language and appearance controls sit below the lists.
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

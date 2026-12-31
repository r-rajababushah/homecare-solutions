# Valley Gas Chulo & Appliance Repair

Static, bilingual appliance-repair website for Kathmandu Valley.

## Project layout

- `index.html`, root `*.html` files and `ne/` contain the published English and Nepali pages.
- `assets/css/` and `assets/js/` contain shared styles and interactions.
- `assets/images/` contains the service illustrations.
- `templates/problems.json` and `templates/problems-ne.json` are the source
  data for generated problem guides.
- `templates/site-config.json` contains business details and service links.
- `templates/problem-template*.html` contain the guide layouts.
- `templates/routes.json` and `_redirects` preserve historical URLs.

## Preview and maintain

```sh
python3 serve.py
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/). The preview supports
the extensionless URLs used in production. Page links and assets use paths
to real files so navigation also works on ordinary static servers.

After editing guide data or templates, rebuild and check the site

```sh
python3 templates/generate.py
python3 templates/check_site.py
node --check assets/js/main.js
```

To refresh only the sitemap, run `python3 templates/build_sitemap.py`.
Use `--check` to verify it without writing. The sitemap lists canonical,
indexable pages and omits modification dates until reliable dates are available.
After changing shared CSS or JavaScript, run
`python3 templates/prepare_navigation.py` to update asset versions in the
published HTML. The full generator runs this automatically.

## Search visibility

The site exposes a clickable phone number, business structured data, canonical
URLs, language alternates and an XML sitemap. Verify the business details and
phone number in Google Business Profile. In Google Search Console, submit
`https://homecaresolutions.store/sitemap.xml`, inspect important pages and check
the setting for inclusion in Search generative AI features.

Google decides whether to crawl, index, rank or display a page in Search or
AI features. These changes cannot guarantee a phone-number result or a Gemini
mention. See Google’s [local business guidance](https://developers.google.com/search/docs/appearance/structured-data/local-business),
[AI search guidance](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)
and [sitemap guidance](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap).

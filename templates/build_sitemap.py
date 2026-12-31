"""Build the sitemap from the published pages' canonical URLs.

Run with `python3 templates/build_sitemap.py` or add `--check` to verify it.
"""
from __future__ import annotations

import argparse
import json
from html.parser import HTMLParser
from pathlib import Path
from xml.sax.saxutils import escape

from flatten_routes import public_path

ROOT = Path(__file__).resolve().parent.parent
SITE = json.loads((ROOT / "templates/site-config.json").read_text(encoding="utf-8"))["url"]
SITEMAP = ROOT / "sitemap.xml"


class PageHead(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.canonicals: list[str] = []
        self.noindex = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if tag == "link" and values.get("rel") == "canonical":
            self.canonicals.append(values.get("href") or "")
        if tag == "meta" and (values.get("name") or "").lower() == "robots":
            self.noindex |= "noindex" in (values.get("content") or "").lower()


def published_pages() -> list[Path]:
    root_pages = sorted(
        p for p in ROOT.glob("*.html") if p.name not in {"index.html", "404.html"}
    )
    ne_pages = sorted((ROOT / "ne").glob("*.html")) if (ROOT / "ne").is_dir() else []
    return [ROOT / "index.html", *root_pages, *ne_pages]


def sitemap_text() -> str:
    urls: set[str] = set()
    for path in published_pages():
        head = PageHead()
        head.feed(path.read_text(encoding="utf-8"))
        if head.noindex:
            continue
        expected = SITE + public_path(path.relative_to(ROOT).as_posix())
        if head.canonicals != [expected]:
            raise ValueError(f"{path.relative_to(ROOT)}: expected canonical {expected}")
        if expected in urls:
            raise ValueError(f"Duplicate canonical: {expected}")
        urls.add(expected)
    # Last-modified dates are omitted until a reliable content revision date is available.
    entries = "\n".join(f"  <url><loc>{escape(url)}</loc></url>" for url in sorted(urls))
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + entries + "\n</urlset>\n"
    )


def write_sitemap() -> None:
    SITEMAP.write_text(sitemap_text(), encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check without writing")
    args = parser.parse_args()
    content = sitemap_text()
    if args.check:
        if not SITEMAP.exists() or SITEMAP.read_text(encoding="utf-8") != content:
            raise SystemExit("sitemap.xml is out of date")
        print("sitemap.xml is current")
    else:
        SITEMAP.write_text(content, encoding="utf-8")
        print(f"Updated sitemap.xml with {content.count('<url>')} canonical URLs")

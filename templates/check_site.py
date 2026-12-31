"""Check published page metadata, internal links, assets and the sitemap locally."""
from __future__ import annotations

import json
from collections import defaultdict
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

from build_sitemap import ROOT, SITE, SITEMAP, published_pages, sitemap_text


class Page(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[str] = []
        self.ids: set[str] = set()
        self.canonicals: list[str] = []
        self.descriptions: list[str] = []
        self.titles: list[str] = []
        self.h1_count = 0
        self.schemas: list[object] = []
        self._capture: str | None = None
        self._text: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        a = dict(attrs)
        if a.get("id"):
            self.ids.add(a["id"])
        if tag == "h1":
            self.h1_count += 1
        if tag == "link" and a.get("rel") == "canonical":
            self.canonicals.append(a.get("href") or "")
        if tag == "meta" and a.get("name") == "description":
            self.descriptions.append(a.get("content") or "")
        if tag in {"a", "link"} and a.get("href"):
            self.links.append(a["href"])
        if tag in {"img", "script"} and a.get("src"):
            self.links.append(a["src"])
        if a.get("data-problems"):
            self.links.extend(item["href"] for item in json.loads(a["data-problems"]))
        if tag == "title" or (tag == "script" and a.get("type") == "application/ld+json"):
            self._capture, self._text = tag, []

    def handle_data(self, data: str) -> None:
        if self._capture:
            self._text.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag != self._capture:
            return
        value = "".join(self._text).strip()
        if tag == "title":
            self.titles.append(value)
        else:
            self.schemas.append(json.loads(value))
        self._capture, self._text = None, []


def local_file(url: str, allow_pretty: bool = False) -> Path | None:
    path = unquote(urlsplit(url).path)
    candidate = ROOT / path.lstrip("/")
    if path.endswith("/"):
        candidate /= "index.html"
    if candidate.is_file():
        return candidate
    if allow_pretty:
        html = Path(str(candidate) + ".html")
        if html.is_file():
            return html
    return None


def main() -> None:
    errors: list[str] = []
    pages: dict[Path, Page] = {}
    titles: dict[str, list[str]] = defaultdict(list)
    for path in published_pages():
        page = Page()
        try:
            page.feed(path.read_text(encoding="utf-8"))
        except (ValueError, KeyError) as exc:
            errors.append(f"{path.relative_to(ROOT)}: invalid page data: {exc}")
            continue
        pages[path] = page
        if len(page.canonicals) != 1 or len(page.titles) != 1 or len(page.descriptions) != 1 or page.h1_count != 1:
            errors.append(f"{path.relative_to(ROOT)}: expected one canonical, title, description and h1")
        if not page.schemas:
            errors.append(f"{path.relative_to(ROOT)}: missing structured data")
        for title in page.titles:
            titles[title].append(str(path.relative_to(ROOT)))

    for path, page in pages.items():
        if not page.canonicals:
            continue
        for link in page.links:
            # Resolve document links as a plain static server would. Absolute
            # canonical and alternate URLs may use the host's clean routes.
            is_absolute = bool(urlsplit(link).scheme)
            base = SITE + "/" + path.relative_to(ROOT).as_posix()
            absolute = urljoin(page.canonicals[0] if is_absolute else base, link)
            parts = urlsplit(absolute)
            if parts.scheme not in {"http", "https"} or parts.netloc != urlsplit(SITE).netloc:
                continue
            target = local_file(absolute, allow_pretty=is_absolute)
            if target is None:
                errors.append(f"{path.relative_to(ROOT)}: missing {link}")
            elif parts.fragment and target in pages and unquote(parts.fragment) not in pages[target].ids:
                errors.append(f"{path.relative_to(ROOT)}: missing anchor {link}")
    for title, paths in titles.items():
        if len(paths) > 1:
            errors.append(f"Duplicate title {title!r}: {', '.join(paths[:4])}")
    if SITEMAP.read_text(encoding="utf-8") != sitemap_text():
        errors.append("sitemap.xml is out of date")
    if errors:
        print("\n".join(errors[:50]))
        raise SystemExit(f"{len(errors)} checks failed")
    print(f"Checked {len(pages)} published pages, links, metadata and sitemap")


if __name__ == "__main__":
    main()

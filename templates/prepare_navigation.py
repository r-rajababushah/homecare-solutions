"""Write links to real files so navigation also works on plain static hosts.

Canonical and language-alternate URLs remain the extensionless public URLs.
Run after flattening the generated pages.
"""
from __future__ import annotations

import hashlib
import os
import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
ATTRIBUTE = re.compile(r"""(?<![\w-])(?P<key>href|src)\s*=\s*(?P<quote>["'])(?P<url>/[^"']*)(?P=quote)""", re.I)
JSON_HREF = re.compile(r'("href"\s*:\s*")(/[^"]+)(")')


def file_link(url: str, page: Path) -> str:
    """Resolve a root-relative site URL to a file relative to this document."""
    if not url.startswith("/") or url.startswith("//"):
        return url
    parts = urlsplit(url)
    target = ROOT / parts.path.lstrip("/")
    if parts.path.endswith("/"):
        target /= "index.html"
    elif not target.is_file():
        target = Path(str(target) + ".html")
    if not target.is_file():
        raise ValueError(f"{page.relative_to(ROOT)}: missing target {url}")
    # A custom 404 can be served at any depth, so keep its links root-relative.
    if page == ROOT / "404.html":
        result = "/" + target.relative_to(ROOT).as_posix()
    else:
        result = Path(os.path.relpath(target, page.parent)).as_posix()
    return result + ("?" + parts.query if parts.query else "") + ("#" + parts.fragment if parts.fragment else "")


def prepare_navigation() -> None:
    root_pages = sorted(
        p for p in ROOT.glob("*.html") if p.name not in {"index.html", "404.html"}
    )
    ne_pages = sorted((ROOT / "ne").glob("*.html")) if (ROOT / "ne").is_dir() else []
    pages = [ROOT / "index.html", ROOT / "404.html", *root_pages, *ne_pages]
    versions = {
        name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest()[:8]
        for name in ("assets/css/style.css", "assets/js/config.js", "assets/js/main.js")
    }
    for page in pages:
        content = page.read_text(encoding="utf-8")
        updated = ATTRIBUTE.sub(
            lambda m: f'{m["key"]}={m["quote"]}{file_link(m["url"], page)}{m["quote"]}', content
        )
        # The homepage also stores issue links in JSON inside data-problems.
        updated = JSON_HREF.sub(lambda m: m[1] + file_link(m[2], page) + m[3], updated)
        for name, version in versions.items():
            updated = re.sub(r"(" + re.escape(name) + r"\?v=)[a-f0-9]+", lambda m: m[1] + version, updated)
        if updated != content:
            page.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    prepare_navigation()

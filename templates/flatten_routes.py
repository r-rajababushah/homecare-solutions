"""Publish service, area and problem pages at one URL level per language.

The generators use their historical paths as inputs. This final step moves
their output, rewrites local links and retains permanent redirects.
"""
import json
import posixpath
import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "templates" / "routes.json"
SITE = "https://homecaresolutions.store"
LEGACY = re.compile(r"^(?:ne/)?(?:services|areas|problems)/.+\.html$")
ATTR = re.compile(r'''(?P<key>\b(?:href|src|data-guide|data-mobile-guide|data-selected-guide)\s*=\s*)(?P<q>["'])(?P<url>[^"']*)(?P=q)''', re.I)
JSON_HREF = re.compile(r'("href"\s*:\s*")([^"]+)(")')


def public_path(path):
    path = path.removeprefix("pages/")
    if path == "index.html":
        return "/"
    if path == "ne/index.html":
        return "/pages/ne/"
    return "/pages/" + path.removesuffix(".html")


def file_path(path):
    """A link to an actual file also works on ordinary static file servers."""
    public = public_path(path)
    if public == "/":
        return public
    return public + "index.html" if public.endswith("/") else public + ".html"


def flatten():
    routes = json.loads(MANIFEST.read_text()) if MANIFEST.exists() else {}
    for path in ROOT.rglob("*.html"):
        rel = path.relative_to(ROOT).as_posix()
        if LEGACY.match(rel):
            dest = ("ne/" if rel.startswith("ne/") else "") + path.name
            if dest in routes.values() and routes.get(rel) != dest:
                raise ValueError(f"Route collision: {rel} -> {dest}")
            routes[rel] = dest

    def rewrite(url, origin):
        if url.startswith(SITE + "/"):
            return SITE + rewrite(url[len(SITE):], origin)
        if not url or url.startswith(("#", "//")) or re.match(r"^[a-z][a-z0-9+.-]*:", url, re.I):
            return url
        parts = urlsplit(url)
        path = parts.path
        if not path:
            return url
        if path == "/":
            return url
        resolved = posixpath.normpath(path.lstrip("/") if path.startswith("/")
                                      else posixpath.join(posixpath.dirname(origin), path))
        if resolved == ".":
            resolved = "index.html"
        if path.endswith("/"):
            resolved = posixpath.join(resolved, "index.html") if resolved else "index.html"
        dest = routes.get(resolved, resolved)
        if dest.endswith(".html"):
            result = file_path(dest)
        elif (ROOT / "pages" / (dest + ".html")).is_file():
            result = file_path(dest + ".html")
        elif dest == "ne" or dest == "ne/index":
            result = file_path("ne/index.html")
        else:
            result = "/" + dest
        return result + ("?" + parts.query if parts.query else "") + ("#" + parts.fragment if parts.fragment else "")

    # Read before moving: relative links refer to each page's original location.
    pages = []
    for path in ROOT.rglob("*.html"):
        rel = path.relative_to(ROOT).as_posix()
        if "templates" not in path.relative_to(ROOT).parts:
            pages.append((path, rel))
    # A newly generated legacy page takes precedence over its previous output.
    pages.sort(key=lambda item: item[1] in routes)
    for path, rel in pages:
        content = path.read_text(encoding="utf-8")
        content = ATTR.sub(lambda m: m["key"] + m["q"] + rewrite(m["url"], rel) + m["q"], content)
        content = JSON_HREF.sub(lambda m: m[1] + rewrite(m[2], rel) + m[3], content)
        # Canonicals, structured data, and social metadata use absolute URLs.
        def canonical_url(match):
            url = rewrite(match[0], rel)
            if url.startswith(SITE + "/pages/"):
                url = url.removesuffix("index.html") if url.endswith("/index.html") else url.removesuffix(".html")
            return url
        content = re.sub(re.escape(SITE) + r'/[A-Za-z0-9_./-]+', canonical_url, content)
        dest = ROOT / "pages" / routes[rel] if rel in routes else path
        dest.parent.mkdir(parents=True, exist_ok=True)
        if not dest.exists() or dest.read_text(encoding="utf-8") != content:
            dest.write_text(content, encoding="utf-8")
        if dest != path:
            path.unlink()
    for base in (ROOT / "services", ROOT / "areas", ROOT / "problems",
                 ROOT / "ne" / "services", ROOT / "ne" / "areas", ROOT / "ne" / "problems"):
        if base.exists():
            for directory in sorted((p for p in base.rglob("*") if p.is_dir()),
                                    key=lambda p: len(p.parts), reverse=True):
                if not any(directory.iterdir()):
                    directory.rmdir()
            if not any(base.iterdir()):
                base.rmdir()
    MANIFEST.write_text(json.dumps(dict(sorted(routes.items())), indent=2) + "\n", encoding="utf-8")
    redirects = ["# Permanent redirects from the previous nested URLs."]
    for old, new in sorted(routes.items()):
        redirects.append(f"/{old} {public_path(new)} 301")
        redirects.append(f"/{old.removesuffix('.html')} {public_path(new)} 301")
    redirects.extend(["", "# Retired booking URLs", "/book / 301", "/book.html / 301"])
    redirects.extend(["", "# Redirect previous short URLs to the published pages."])
    for page in sorted((ROOT / "pages").rglob("*.html")):
        physical = page.relative_to(ROOT).as_posix()
        public = public_path(physical)
        old = "/" + physical.removeprefix("pages/").removesuffix(".html")
        if old.endswith("/index"):
            old = old.removesuffix("index")
        redirects.append(f"{old} {public} 301")
        redirects.append(f"{old.rstrip('/')}.html {public} 301" if old.endswith("/")
                         else f"{old}.html {public} 301")
    (ROOT / "_redirects").write_text("\n".join(redirects) + "\n", encoding="utf-8")


if __name__ == "__main__":
    flatten()

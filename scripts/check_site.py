#!/usr/bin/env python3
"""Offline checks on the built site: preserved URLs, internal links and anchors, canonical and metadata files."""
from __future__ import annotations

import argparse
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
SECRET = re.compile(r"hf_[A-Za-z0-9]{20,}|BEGIN (RSA |EC )?PRIVATE KEY|\"private_key\"|AIza[0-9A-Za-z_-]{35}|ghp_[A-Za-z0-9]{30,}|gho_[A-Za-z0-9]{30,}")


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.links, self.canonical = set(), [], None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.add(a["id"])
        if tag == "a" and a.get("href"):
            self.links.append(a["href"])
        if tag == "link" and a.get("rel") == "canonical":
            self.canonical = a.get("href")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", required=True)
    site = Path(ap.parse_args().site)
    problems: list[str] = []
    pages: dict[Path, Page] = {}
    for f in site.rglob("*.html"):
        p = Page()
        p.feed(f.read_text(encoding="utf-8", errors="replace"))
        pages[f] = p
    for name in (ROOT / "data" / "preserved-urls.txt").read_text().split():
        if not (site / name).is_file():
            problems.append(f"preserved URL missing: /{name}")
    for required in ("sitemap.xml", "robots.txt", "llms.txt", "404.html", "index.html"):
        if not (site / required).is_file():
            problems.append(f"missing {required}")
    for f, p in pages.items():
        for href in p.links:
            u = urlsplit(href)
            if u.scheme or u.netloc or href.startswith(("mailto:", "javascript:")):
                continue
            target = f if not u.path else (site / u.path.lstrip("/") if u.path.startswith("/") else (f.parent / unquote(u.path)))
            if target.is_dir():
                target = target / "index.html"
            if not target.is_file():
                problems.append(f"{f.relative_to(site)}: broken link {href}")
            elif u.fragment and target in pages and u.fragment not in pages[target].ids:
                problems.append(f"{f.relative_to(site)}: missing anchor {href}")
    for f in site.rglob("*"):
        if f.is_file() and f.suffix in {".html", ".md", ".txt", ".json", ".js", ".xml"}:
            if SECRET.search(f.read_text(encoding="utf-8", errors="ignore")):
                problems.append(f"possible secret in {f.relative_to(site)}")
    for p in problems:
        print("FAIL", p)
    print(f"{len(pages)} pages checked, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())

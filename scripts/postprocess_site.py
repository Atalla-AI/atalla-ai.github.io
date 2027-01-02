#!/usr/bin/env python3
"""Add redirect stubs so every URL of the previous site (data/preserved-urls.txt) still resolves."""
from __future__ import annotations

import argparse
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://atalla-ai.github.io/"


NOT_FOUND = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Page not found | Atalla</title><meta name="description" content="This Atalla documentation page does not exist. Start again from the home page."><meta name="robots" content="noindex"><link rel="canonical" href="https://atalla-ai.github.io/404.html"><link rel="icon" href="/favicon.svg">
<style>:root{color-scheme:light dark}body{font:16px/1.6 system-ui,sans-serif;max-width:40rem;margin:4rem auto;padding:0 1rem}a{color:#1f4fd8}@media(prefers-color-scheme:dark){a{color:#8fb0ff}}</style></head>
<body><main><h1>Page not found</h1><p>That page does not exist. Pages of the previous Atalla site keep their addresses and redirect to the new ones.</p>
<ul><li><a href="/">Home</a></li><li><a href="/user-guide/getting-started.html">Get started</a></li><li><a href="/llms.txt">llms.txt</a></li></ul></main></body></html>
"""


def stub(target: str) -> str:
    url = html.escape(BASE + target, quote=True)
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Moved</title>'
            f'<link rel="canonical" href="{url}"><meta http-equiv="refresh" content="0; url=/{html.escape(target)}">'
            f'<meta name="description" content="This page moved to a new address."><meta name="robots" content="noindex"></head><body><p>This page moved to <a href="/{html.escape(target)}">{url}</a>.</p></body></html>')


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--staged", required=True)
    args = ap.parse_args()
    site = Path(args.staged) / "website" / "_site"
    made = 0
    for name in (ROOT / "data" / "preserved-urls.txt").read_text().split():
        if not name.endswith(".html"):
            continue
        old = site / name
        if name == "index.html":
            continue
        target = f"user-guide/{name}"
        if old.exists():
            continue
        if not (site / target).exists():
            raise SystemExit(f"preserved URL {name} has no new page at {target}")
        old.write_text(stub(target), encoding="utf-8")
        made += 1
    (site / "404.html").write_text(NOT_FOUND, encoding="utf-8")
    print(f"redirect stubs written: {made}")


if __name__ == "__main__":
    main()

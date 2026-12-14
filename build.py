"""Render content/*.md to site/. Fails on a broken internal link."""

import re
import shutil
import sys
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent
PAGES = [
    ("index", "Home"), ("getting-started", "Getting started"), ("installation", "Installation"),
    ("architecture", "Architecture"), ("sdk", "SDK reference"), ("cli", "CLI reference"),
    ("recipes", "Recipes"), ("sql", "SQL guide"), ("gpu", "GPU support"), ("status", "Dependencies and inference"), ("compatibility", "Dependency compatibility"), ("sm120", "SM120 build guide"),
    ("marimo", "marimo notebooks"), ("local-workflow", "Local workflow (Zed and Claude)"), ("firebase", "Firebase"), ("huggingface", "Hugging Face"),
    ("agent-skills", "Agent Skills and MCP"), ("security", "Security"), ("benchmarks", "Benchmarks"),
    ("troubleshooting", "Troubleshooting"), ("contributing", "Contributing"), ("releases", "Release notes"),
]
STYLE = """
:root{color-scheme:light dark;--line:#8884}
body{margin:0;font:16px/1.6 system-ui,sans-serif;display:flex;flex-wrap:wrap}
nav{width:14rem;padding:1.5rem;border-right:1px solid var(--line)}
nav a{display:block;text-decoration:none;color:inherit;padding:.15rem 0}
nav a[aria-current]{font-weight:700}
main{flex:1;min-width:0;max-width:48rem;padding:1.5rem 2rem}
pre{overflow-x:auto;padding:.75rem;border:1px solid var(--line);border-radius:6px}
table{border-collapse:collapse;display:block;overflow-x:auto}
td,th{border:1px solid var(--line);padding:.3rem .6rem;text-align:left}
footer{margin-top:3rem;border-top:1px solid var(--line);font-size:.85rem}
@media(max-width:700px){nav{width:100%;border:0;border-bottom:1px solid var(--line)}
nav a{display:inline-block;margin-right:.8rem}main{padding:1rem}}
"""
TEMPLATE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · Atalla</title><link rel="stylesheet" href="style.css"></head>
<body><nav aria-label="Documentation"><strong>Atalla</strong>{nav}</nav>
<main>{body}<footer><p>Atalla is named in honor of Mohamed M. Atalla, who with Dawon Kahng developed
the first successful MOSFET in 1959. This independent project has no affiliation with, or
endorsement from, either person's estate or employers, or any hardware vendor.</p></footer></main>
</body></html>
"""


def build(out: Path = ROOT / "site") -> list[str]:
    shutil.rmtree(out, ignore_errors=True)
    out.mkdir()
    (out / "style.css").write_text(STYLE)
    names = {f"{slug}.html" for slug, _ in PAGES}
    broken = []
    for slug, title in PAGES:
        body = markdown.markdown((ROOT / "content" / f"{slug}.md").read_text(),
                                 extensions=["tables", "fenced_code", "toc"])
        broken += [f"{slug}: {link}" for link in re.findall(r'href="(?!https?:|#)([^"#]+)', body)
                   if link not in names]
        nav = "".join(
            f'<a href="{s}.html"{" aria-current=\"page\"" if s == slug else ""}>{t}</a>' for s, t in PAGES)
        (out / f"{slug}.html").write_text(TEMPLATE.format(title=title, nav=nav, body=body))
    return broken


if __name__ == "__main__":
    problems = build()
    if problems:
        sys.exit("broken links: " + ", ".join(problems))
    print(f"built {len(PAGES)} pages")

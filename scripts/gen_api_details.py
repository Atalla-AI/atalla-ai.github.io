#!/usr/bin/env python3.13
"""Generate the 'API reference by module' guide pages from the staged Atalla source (ast only; nothing is imported).

Every public class, function, constant and method/property gets a section with signature, parameter table, return annotation,
exceptions raised in the body, the source docstring (or an explicit "signature only" label) and a link to the pinned source line.
Usage: gen_api_details.py STAGED_DIR   (writes STAGED_DIR/website/user_guide/api-*.qmd)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from api_model import build_model  # noqa: E402

GROUPS = [
    ("api-core", "API: pipelines, datasets and errors", "Pipeline, Dataset, the executor, planner, graph and the exception hierarchy.",
     ["atalla", "atalla.builder", "atalla.core", "atalla.datasets", "atalla.exceptions", "atalla.lineage", "atalla.config", "atalla.capabilities", "atalla.cli"]),
    ("api-quality", "API: quality, transforms and AI datasets", "Quality checks and reports, transforms and AI dataset preparation.",
     ["atalla.quality", "atalla.transforms", "atalla.ai", "atalla.artifacts", "atalla.storage", "atalla.integrations"]),
    ("api-engines", "API: engines (DuckDB, RAPIDS, GPU suite)", "SQL engine, the RAPIDS worker protocol and the GPU analytics suite.", ["atalla.engines"]),
    ("api-inference", "API: inference", "InferenceConfig, engines, model admission, structured output and tool parsing.", ["atalla.inference"]),
    ("api-runtime", "API: local runtime and molab bridge", "The loopback runtime, permissions, the Pair bridge and the molab agent.", ["atalla.runtime"]),
    ("api-compatibility", "API: compatibility and dependency planning", "Environment inventory, resolver, guarded pip, stack graph and release admission.", ["atalla.compatibility"]),
    ("api-native-security", "API: native loader and security", "Manifest-approved native library loader, path, redaction and SQL policies.", ["atalla.native", "atalla.security"]),
]


def clean(t: str) -> str:
    return t.replace("``", "`")


def esc(s: str) -> str:
    return s.replace("|", "\\|").replace("\n", " ")


def belongs(module: str, prefixes: list[str]) -> bool:
    return any(module == m or (m != "atalla" and module.startswith(m + ".")) for m in prefixes)


def render(key: str, e: dict, sha: str, level: int) -> list[str]:
    h = "#" * level
    out = [f"{h} `{e['name']}` {{#{key}}}", ""]
    src = f"https://github.com/Atalla-AI/atalla/blob/{sha}/{e['file']}#L{e['line']}"
    how = "source docstring" if e["doc"] else "signature only"
    out += [f"*{e['kind']}* · `{e['module']}` · [source]({src}){{.gd-no-link}} · documentation: **{how}**", ""]
    if e["doc"]:
        out += [clean(e["doc"]), ""]
    if e["kind"] in ("class", "function", "method", "property"):
        args = ", ".join(f"{p['name']}{(': ' + p['annotation']) if p['annotation'] else ''}{(' = ' + p['default']) if p['default'] != '' else ''}" for p in e["params"])
        sig = f"{e['name']}({args})" if e["kind"] != "property" else e["name"]
        if e["returns"]:
            sig += f" -> {e['returns']}"
        if e["kind"] == "class" and e["bases"]:
            sig = f"class {e['name']}({', '.join(e['bases'])})" + (f"\n{e['name']}({args})" if args else "")
        out += ["```python", sig, "```", ""]
    if e["kind"] == "const":
        out += [f"Value in source: `{(e.get('value') or '').replace(chr(10), ' ')[:160]}`", ""]
    if e["params"] and e["kind"] != "property":
        out += ["| Parameter | Type | Default |", "|---|---|---|"]
        out += [f"| `{p['name']}` | `{esc(p['annotation']) or '-'}` | `{esc(p['default']) or '-'}` |" for p in e["params"]]
        out.append("")
    if e["raises"]:
        out += ["**Raises:** " + ", ".join(f"`{r}`" for r in e["raises"]), ""]
    return out


def main() -> None:
    staged = Path(sys.argv[1])
    sha = re.search(r'"commit":\s*"([0-9a-f]{40})"', (staged / "STAGED_FROM.json").read_text()).group(1)
    model = build_model(staged / "src" / "atalla")
    ug = staged / "website" / "user_guide"
    used: set[str] = set()
    for slug, title, desc, prefixes in GROUPS:
        out = ["---", f'title: "{title}"', f'description: "{desc}"', "---", "", "::: {.callout-note}",
               "Generated from the pinned SDK source by static analysis (nothing is imported: no torch, vLLM or CUDA). "
               "Each section says whether its text is the source docstring or only the signature.", ":::", ""]
        modules = sorted({e["module"] for k, e in model.items() if e["kind"] != "module" and belongs(e["module"], prefixes)})
        for m in modules:
            keys = [k for k, e in model.items() if e["module"] == m and e["kind"] in ("class", "function", "const")]
            if not keys:
                continue
            out += [f"## `{m}`", ""]
            if m in model and model[m]["doc"]:
                out += [clean(model[m]["doc"]), ""]
            for k in keys:
                used.add(k)
                out += render(k, model[k], sha, 3)
                for mk, me in model.items():
                    if mk.startswith(k + ".") and me["kind"] in ("method", "property"):
                        used.add(mk)
                        out += render(mk, me, sha, 4)
        (ug / f"{slug}.qmd").write_text("\n".join(out) + "\n", encoding="utf-8")
    left = [k for k, e in model.items() if e["kind"] != "module" and k not in used]
    documented = sum(1 for k in used if model[k]["doc"])
    print(f"wrote {len(GROUPS)} API pages covering {len(used)} objects ({documented} with docstrings); not placed: {len(left)} {left[:5]}")


if __name__ == "__main__":
    main()

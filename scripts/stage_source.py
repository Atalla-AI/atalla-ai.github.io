#!/usr/bin/env python3
"""Stage the Atalla SDK at an immutable revision and overlay this repository's website/ sources.

The SDK repository stays authoritative for source, release metadata, evidence and generated references.
This repository owns the site configuration, hand-written guide pages and deployment.  Nothing is
installed or imported: staging is file copying only (no vLLM, no CUDA).

Usage:
    python scripts/stage_source.py                       # revision from SOURCE.lock.json, remote clone
    python scripts/stage_source.py --sdk-repo ../Project-Atalla   # local checkout (git archive)

Result: _src/atalla/ holding the SDK tree at the pinned commit (Great Docs finds src/atalla natively) and this
repository's website/ overlaid, with SDK_COMMIT replaced in great-docs.yml so source links never move.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOCK = ROOT / "SOURCE.lock.json"
SDK_URL = "https://github.com/Atalla-AI/atalla"

def run(*cmd: str, cwd: Path | None = None) -> str:
    return subprocess.run(cmd, cwd=cwd, check=True, text=True, capture_output=True).stdout.strip()


def fetch(sdk_repo: str | None, rev: str, out: Path) -> None:
    out.mkdir(parents=True)
    if sdk_repo and Path(sdk_repo).is_dir():
        got = run("git", "-C", sdk_repo, "rev-parse", rev)
        if got != rev:
            sys.exit(f"revision {rev} does not resolve to itself in {sdk_repo} ({got})")
        archive = subprocess.run(["git", "-C", sdk_repo, "archive", rev], check=True, capture_output=True).stdout
        subprocess.run(["tar", "-x", "-C", str(out)], input=archive, check=True)
    else:
        url = sdk_repo or SDK_URL
        run("git", "init", "-q", str(out))
        run("git", "-C", str(out), "fetch", "-q", "--depth", "1", url, rev)
        run("git", "-C", str(out), "-c", "advice.detachedHead=false", "checkout", "-q", "FETCH_HEAD")
        got = run("git", "-C", str(out), "rev-parse", "HEAD")
        if got != rev:
            sys.exit(f"fetched {got}, expected {rev}")
        shutil.rmtree(out / ".git")                   # the staged tree is a snapshot, not a checkout


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sdk-repo", help="local SDK checkout or alternative clone URL (default: the public repository)")
    ap.add_argument("--rev", help="40-hex SDK commit (default: SOURCE.lock.json)")
    ap.add_argument("--out", default=str(ROOT / "_src" / "atalla"))
    args = ap.parse_args()

    lock = json.loads(LOCK.read_text())
    rev = args.rev or lock["sdk"]["commit"]
    if not re.fullmatch(r"[0-9a-f]{40}", rev):
        sys.exit("the SDK revision must be a full 40-character commit SHA (immutable)")
    out = Path(args.out)
    if out.exists():
        shutil.rmtree(out)
    fetch(args.sdk_repo, rev, out)

    if not (out / "src" / "atalla" / "__init__.py").is_file():
        sys.exit("staged tree has no src/atalla/__init__.py")
    shutil.copytree(ROOT / "website", out / "website", dirs_exist_ok=True,
                    ignore=shutil.ignore_patterns("_site", "_quarto", ".quarto", "__pycache__"))
    cfg = out / "website" / "great-docs.yml"
    cfg.write_text(cfg.read_text(encoding="utf-8").replace("SDK_COMMIT", rev), encoding="utf-8")   # immutable source links
    (out / "STAGED_FROM.json").write_text(json.dumps({"sdk_repository": SDK_URL, "commit": rev}, indent=1) + "\n")
    subprocess.run([sys.executable, str(ROOT / "scripts" / "gen_api_details.py"), str(out)], check=True)
    print(f"staged SDK {rev} -> {out}")


if __name__ == "__main__":
    main()

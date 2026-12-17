#!/usr/bin/env bash
# Stage the pinned SDK, build with Great Docs + Quarto (CPU only, no venv), post-process, optionally validate.
# Usage: scripts/build_site.sh [--validate] [path-to-local-SDK-checkout]
set -euo pipefail
cd "$(dirname "$0")/.."
VALIDATE=0; SDK_ARG=()
for a in "$@"; do [ "$a" = "--validate" ] && VALIDATE=1 || SDK_ARG=(--sdk-repo "$a"); done
PY=python3.13
command -v quarto >/dev/null || { echo "standalone Quarto 1.11.9 not found (see requirements-docs.txt)"; exit 1; }
export QUARTO_PYTHON="$(command -v $PY)" PYTHONDONTWRITEBYTECODE=1
GD_SHA=$($PY -c "import json;print(json.load(open('SOURCE.lock.json'))['great_docs']['commit'])")
GD="${GREAT_DOCS_SRC:-${XDG_CACHE_HOME:-$HOME/.cache}/atalla-docs/great-docs-${GD_SHA:0:8}}"
if [ ! -d "$GD/great_docs" ]; then
  mkdir -p "$GD" && git init -q "$GD" && git -C "$GD" fetch -q --depth 1 https://github.com/posit-dev/great-docs.git "$GD_SHA" \
    && git -C "$GD" -c advice.detachedHead=false checkout -q FETCH_HEAD && rm -rf "$GD/.git"
fi
export PYTHONPATH="$GD${EXTRA_PYTHONPATH:+:$EXTRA_PYTHONPATH}"
STAGE="$(mktemp -d)"; trap 'rm -rf "$STAGE"' EXIT
$PY scripts/stage_source.py --out "$STAGE/atalla" "${SDK_ARG[@]}"
export STAGED="$STAGE/atalla"
# llms.txt needs the package importable. Importing atalla never loads torch, vLLM or CUDA; its CPU dependencies come from SDK_DEPS_PATH (CI: pip-installed).
export PYTHONPATH="$STAGED/src${SDK_DEPS_PATH:+:$SDK_DEPS_PATH}:$PYTHONPATH" CUDA_VISIBLE_DEVICES=""
( cd "$STAGED" && $PY -m great_docs.cli build --config website/great-docs.yml )
$PY scripts/postprocess_site.py --staged "$STAGED"
rm -rf _site && cp -a "$STAGED/website/_site" _site
if [ "$VALIDATE" = 1 ]; then
  mkdir -p reports
  ( cd "$STAGED" && $PY -m great_docs.cli seo --config website/great-docs.yml ) | tee reports/great-docs-seo.txt
  $PY scripts/check_site.py --site "$STAGED/website/_site"
  ( cd "$STAGED" && $PY -m great_docs.cli check-links --config website/great-docs.yml --docs-only ) \
    || ( sleep 10; cd "$STAGED" && $PY -m great_docs.cli check-links --config website/great-docs.yml --docs-only )
fi
echo "site ready: $(pwd)/_site"

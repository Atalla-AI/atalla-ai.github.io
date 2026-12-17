# Atalla documentation

Source of https://atalla-ai.github.io/, built with **Posit Great Docs** (Quarto based) from the SDK commit pinned in `SOURCE.lock.json`.

- `website/` — `great-docs.yml`, the home page and hand-written guide pages (`website/user_guide/*.qmd`).
- `scripts/stage_source.py` — stages the pinned SDK commit and overlays `website/`; `scripts/gen_api_details.py` writes the API-by-module pages from the SDK source with `ast` (nothing is imported).
- `scripts/build_site.sh [--validate] [path-to-local-SDK-checkout]` — builds `_site/`, adds redirect stubs for every URL of the previous site (`data/preserved-urls.txt`), then optionally runs the Great Docs SEO audit, `scripts/check_site.py` and the Great Docs link check.
- Needs Python 3.13 and standalone Quarto 1.11.9 on `PATH`; Great Docs is fetched at the commit in `SOURCE.lock.json` (or set `GREAT_DOCS_SRC`). No virtual environment.

Pages deploys from `main` only, in `Atalla-AI/atalla-ai.github.io` only (`.github/workflows/pages.yml`). Rollback: revert the merge and let the workflow redeploy, or re-run the deploy of an earlier successful run.

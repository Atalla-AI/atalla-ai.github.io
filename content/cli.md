# CLI reference

Run as `atalla` or `python3.13 -m atalla`. `--help` works on every command.

| Command | Purpose |
| --- | --- |
| `doctor`, `capabilities` | check engines and why some are unusable |
| `dataset inspect\|profile\|validate` | read-only checks |
| `dataset deduplicate\|redact\|export` | write a new file |
| `sql query "SELECT ..." -t name=path` | restricted read-only SQL |
| `pipeline validate\|plan\|run FILE` | work with a specification |
| `pipeline export-marimo FILE -o nb.py` | notebook that runs when asked |
| `report generate FILE` | quality report |
| `runtime serve -w DIR` | local API for Studio |
| `mcp serve -w DIR` | local MCP server |
| `schema export DIR` | shared JSON Schemas |

Exit codes: `0` success, `1` failed check or error, `2` invalid input, `3` refused for safety.

## `atalla env` (read-only dependency compatibility)

CPU-only. Nothing here installs anything except `env install`, which needs `--confirm-install`. Exit codes: `0` ok/accept, `1` differs or resolver failed,
`2` invalid input, `3` blocked/unverified/refused, `4` dirty install. See [Dependency compatibility](compatibility.html).

| Command | Purpose |
| --- | --- |
| `env snapshot -o s.json` | inventory this environment (packages, `Requires-Dist`, wheel tags, GPU facts, three fingerprints) |
| `env diff A B` | package and metadata differences between two snapshots |
| `env resolve s.json -r REQ` / `--profile NAME` | pip dry run with every installed package pinned, then verify |
| `env plan s.json report.json -r REQ` | verify an existing `pip install --dry-run --report` |
| `env check-plan` / `env install` | freshness check; guarded hashed-wheel install with no rollback |
| `env scan` / `env drift` / `env issues` | upstream metadata scan, drift events, deduplicated issue proposals |
| `env verify` / `env validate-evidence` / `env profiles` / `env report` / `env doctor` | validators, profile manifest, metrics, health |


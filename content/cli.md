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

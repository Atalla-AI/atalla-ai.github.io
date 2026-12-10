# SQL guide

```bash
atalla sql query "select category, count(*) as n from t group by 1" -t t=tickets.csv
```

- One `SELECT` statement. Anything that writes, installs, attaches or changes settings
  is refused.
- Only the files you register are readable; DuckDB's external access is disabled and
  its configuration locked.
- Row limit and timeout apply (`--max-rows`, `--timeout`).

## Sirius (experimental, untested)

[Sirius](https://github.com/sirius-db/sirius) is a GPU extension for DuckDB 2.0.1 and
later. The SDK pins DuckDB 1.5, so Sirius is tried in the separate Sirius notebook.
It needs compute capability 7.5 or higher and io_uring, and it can fall back to CPU
without an error, so check `sirius_status()` before believing a timing.

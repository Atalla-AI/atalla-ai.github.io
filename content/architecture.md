# Architecture

```text
 CLI   Python API   MCP   marimo notebooks   Studio (browser)
  \        |         |           |                 | loopback + token
   +-------+---------+-----------+------- local runtime
                      |
        pipeline specification (JSON/YAML DAG)
                      |
        executor -> DuckDB / Polars (CPU)
                 -> cuDF, Sirius, atalla-cuda (optional, experimental)
                      |
        files: Parquet/JSONL/CSV, manifests, reports
```

- **One specification** describes a pipeline. Every interface produces or runs it, and
  its execution order is deterministic.
- **Data stays on your machine.** The optional cloud service holds metadata only.
- **No silent fallback.** If a GPU engine is requested and unusable, the run fails unless
  the specification allows CPU fallback. Reports name the backend that ran.

| Repository | Visibility | Role |
| --- | --- | --- |
| `atalla` | public | SDK, CLI, local runtime, MCP server |
| `atalla-cuda` | public | optional `sm_120` kernels |
| `atalla-notebooks` | public | marimo validation notebooks |
| `atalla-studio` | private | visual workspace |

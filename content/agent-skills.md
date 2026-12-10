# Agent Skills and MCP

Copy a folder from [`skills/`](https://github.com/Atalla-AI/atalla/tree/feat/v0.1.0-alpha/skills)
to `~/.claude/skills/`: data engineering, data quality, pipeline design, SQL, GPU
processing and marimo export.

```bash
atalla mcp serve --workspace ~/atalla-data
```

Eight tools, all bound to the workspace: `atalla_list_datasets`,
`atalla_profile_dataset`, `atalla_validate_pipeline`, `atalla_plan_pipeline`,
`atalla_query_dataset`, `atalla_prepare_rag_dataset`,
`atalla_generate_quality_report`, `atalla_export_pipeline`.

Tool results can include your data and are sent to whatever model the agent uses.

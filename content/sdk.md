# SDK reference

```python
from atalla import Dataset, Pipeline

result = (
    Pipeline(engine="cpu")
    .load(Dataset.from_parquet("support-tickets.parquet"))
    .remove_duplicates()
    .redact_pii()
    .export("cleaned.parquet")
    .execute()
)
print(result["final_rows"], result["manifest"])
```

The dataset's folder is the workspace. Existing files are not overwritten unless asked.

**Datasets:** `Dataset.from_csv`, `from_jsonl`, `from_parquet`, `from_file`.

**Pipeline steps:** `load`, `profile`, `filter`, `aggregate`, `sql`, `normalize_text`,
`remove_duplicates`, `remove_near_duplicates`, `detect_pii`, `redact_pii`, `validate`,
`route_review`, `sample`, `split`, `count_tokens`, `rag_chunk`, `format_sft`, `export`.

**Running:** `to_spec()`, `plan()`, `execute()`.

`join`, `union` and `dedupe_embedding` have two inputs or need your own vectors; use
them in a YAML or JSON specification. The JSON Schema is in
[`schemas/`](https://github.com/Atalla-AI/atalla/tree/feat/v0.1.0-alpha/schemas).

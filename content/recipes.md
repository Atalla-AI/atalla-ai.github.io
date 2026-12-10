# Recipes

```bash
atalla dataset deduplicate tickets.csv -o unique.parquet
atalla dataset redact tickets.csv --column customer_message -o redacted.parquet
atalla report generate tickets.csv --text-column customer_message
```

## Retrieval corpus

`load → dedupe_exact → redact_pii → rag_chunk → count_tokens → export`

## Fine-tuning records

`load → dedupe_exact → redact_pii → split → format_sft → export`

Split with `text_column` set so identical texts cannot land in both train and test.

## Mixing sources

Load each source, `sample` the share you want, then `union`. Columns must match.

## Human review

`route_review` holds rows back. Decide on them in Studio, or read `review.jsonl`.

Token counts from the built-in `regex` and `whitespace` tokenizers are estimates, not
your model's token counts.

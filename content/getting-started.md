# Getting started

[Install](installation.html) first. Then run the worked example, which uses synthetic data:

```bash
git clone https://github.com/Atalla-AI/atalla && cd atalla
git checkout da38f6dd77a49027ef78b1947887c57e5e31da5a
python3.13 scripts/make_sample_data.py examples/tickets.csv
python3.13 -m atalla pipeline run examples/support-pipeline.yaml
```

Each run writes `runs/<id>/` with:

| File | Content |
| --- | --- |
| `manifest.json` | pipeline and input/output SHA-256 |
| `rejections.jsonl` | every removed row and why |
| `review.jsonl` | rows held for a person |
| `report.json`, `report.md` | measured counts and limitations |

Rejection and review files contain your records. Protect them like the source data.

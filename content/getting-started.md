# Getting started

[Install](installation.html) first. Then run the worked example, which uses synthetic data:

```bash
git clone https://github.com/Atalla-AI/atalla && cd atalla
git checkout ca2f42e6a4b8d12efd8030bc15646df032007579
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

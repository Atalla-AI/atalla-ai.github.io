# Notebooks

[Sixteen numbered notebooks](https://github.com/Atalla-AI/atalla-notebooks) in **two formats**. Do not assume
they all behave alike.

| Notebooks | Format | Status |
| --- | --- | --- |
| 00-08 (environment, dependencies, RAPIDS, DuckDB, Sirius, native `sm_120` compile/build/correctness, benchmark) | historical molab export of 2026-12-12; `00` and `07` are marimo apps, the rest plain scripts | **frozen byte for byte**; their SHA-256 values are pinned in `NOTEBOOK_MANIFEST.json`. They are evidence of what happened on one machine, not a current guarantee |
| 09-15 (profiling, dedup/privacy, embeddings/cuVS, training data, SDK end to end, Firebase artifacts, release evidence) | plain sequential Python 3.13 (no marimo, widgets, prompts or shell magics) | generated from reviewed sources; tested on the CPU in CI |

09-15 run on synthetic data, install nothing unless `ATALLA_ALLOW_INSTALL=1`, and write `evidence.json` plus a
sanitized ZIP. A missing or wrong SDK gives `DEPENDENCY_BLOCKED` (exit 2) with a stable code such as
`SDK_NOT_IMPORTABLE`, `SDK_SHADOWED` or `SDK_REF_INVALID`, never a crash.

## What the 2026-12-12 molab run showed

| Notebook | Recorded outcome |
| --- | --- |
| 04 Sirius | `BLOCKED_IO_URING`: molab's sandbox does not allow `io_uring`. A platform limitation; Atalla does not try to bypass it |
| 05 native preflight | passed; compute capability 12.0 (RTX PRO 6000 Blackwell) |
| 06 native build | smoke passed; library status `UNVALIDATED` |
| 07 native correctness | 12 tests passed, 0 failed, on that one GPU, **but against a different binary hash than 06 built**; production release remains unvalidated |
| 08 benchmark | `MEASURED` with `cudf: null` in a session with no GPU: a **CPU-only** DuckDB/Polars benchmark, not a GPU result |
| RAPIDS setup | an unpinned `cudf-cu13==26.8.*` install pulled CUDA 13.5 components while the driver exposed CUDA 13.2: `cudaErrorInsufficientDriver`. Pin RAPIDS and the CUDA toolkit to what the driver supports; this is not resolved by Atalla |
| 09 (old version) | `ModuleNotFoundError: atalla` because the install step was off but the import ran anyway. Fixed in the replacement |

## Running on molab

Interactive use only; follow molab's [restrictions](https://marimo.io/pages/molab/restrictions): no remote
control, tunnels, services or unattended jobs. Every GPU step is run by you, on purpose.
For example: `ATALLA_ENABLE_GPU=1` for notebook 11, `ATALLA_ENGINE=gpu` for 13, and
`ATALLA_EVIDENCE_PATHS=...` to give notebook 15 the earlier ZIPs.

Any pipeline can be exported with `atalla pipeline export-marimo`.

# Notebooks

[Sixteen numbered notebooks on `main` (twenty after `atalla-notebooks#5`)](https://github.com/Atalla-AI/atalla-notebooks) in **two formats**. Do not assume
they all behave alike.

| Notebooks | Format | Status |
| --- | --- | --- |
| 00-08 (environment, dependencies, RAPIDS, DuckDB, Sirius, native `sm_120` compile/build/correctness, benchmark) | historical molab export of 2026-12-12; `00` and `07` are marimo apps, the rest plain scripts | **frozen byte for byte**; their SHA-256 values are pinned in `NOTEBOOK_MANIFEST.json`. They are evidence of what happened on one machine, not a current guarantee |
| 09-15 (profiling, dedup/privacy, embeddings/cuVS, training data, SDK end to end, Firebase artifacts, release evidence) | native marimo apps generated from reviewed sources; they also run headless with `scripts/run_notebooks.py` | tested on the CPU in CI; only 09 has a GPU stage on `main`, and it has never run on a GPU |
| 16-19 (RAPIDS preflight, DuckDB/marimo SQL, operation benchmark, same-binary check) and the GPU stages of 10-13 | in the open pull request `atalla-notebooks#5` | CPU-tested against a fake worker; not on `main` yet |

09-19 run on synthetic data, install nothing unless `ATALLA_ALLOW_INSTALL=1`, and write `evidence.json` plus a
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
For example: `ATALLA_ENABLE_GPU=1` for notebooks 09-13, 16 and 18 (one RAPIDS first cell, once per session), `ATALLA_ENGINE=gpu` (also opts in) for 13, and
`ATALLA_EVIDENCE_PATHS=...` to give notebook 15 the earlier ZIPs.

Any pipeline can be exported with `atalla pipeline export-marimo`.

## Pairing Claude Code with a molab GPU notebook (marimo pair)

The supported way to run Atalla's GPU validation interactively is marimo's own **pair** integration: in the running GPU notebook open
**Actions > Pair an agent**, choose your agent and run the copied command on your computer. The command carries a token for that one notebook.
Keep it out of repositories, notebooks, evidence files and chat. The agent then uses `marimo pair list` / `marimo pair execute --token-file ...`
(install the CPU-side client with `pip install marimo`; nothing GPU related is installed locally).

What it is for: running the validated notebooks (23 CuPy, 24 cuVS), reading failures and fixing them without copying evidence by hand.
What it is not: an unattended job runner. A session is the user's own notebook, bounded by molab's limits and restrictions; Atalla does not
keep it alive, host a service in it or use it as a CI runner. If the token expires, pair again.

Results from the first paired session (NVIDIA RTX PRO 6000 Blackwell, compute capability 12.0, CUDA 13.4 compiler, driver 595.71.05):
notebook 23 and notebook 24 both ended `GPU_VALIDATED` against Atalla 0.1.0a11, after the session found and fixed three SDK defects (GPU
Jaccard dtype, cuVS NCCL/cuBLAS and NVRTC loading). Dependency planning, installation and Atalla GPU correctness are separate gates in the evidence.

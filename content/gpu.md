# GPU support

> Newer recorded results (CuPy, cuVS, the native library, a Transformers reference model, and the blocked RAPIDS/vLLM plans) are on the [status page](status.html). The table below predates them.

| Path | Status |
| --- | --- |
| DuckDB, Polars, PyArrow on CPU | tested |
| cuDF adapter | experimental; **no recorded GPU result**. The only 08 run had `cudf: null` and no GPU |
| Sirius adapter | experimental; blocked on molab by `io_uring` (`BLOCKED_IO_URING`) |
| `atalla-cuda` `sm_120` kernels | built and **12 tests passed once** on a RTX PRO 6000 Blackwell (molab, 2026-12-12), but against a different binary than the one built; **experimental, unvalidated** |
| RAPIDS worker (SDK 0.1.0a3/a4 candidate): `filter`, `dedupe_exact`, `profile` (cross-verified), `aggregate`, Jaccard, cuVS, diagnostics | implemented and tested on the CPU against a fake worker; **no recorded GPU run** |
| cuVS similarity | runs in an isolated RAPIDS interpreter through the worker; no recorded GPU run |
| CuPy worker (`dedupe_exact`, Jaccard) on SDK 0.1.0a11 | **GPU validated in one molab session** (RTX PRO 6000 Blackwell, CC 12.0): 18/18 checks against independent CPU references, six dedupe key configurations plus expected rejections; CuPy 14.2.0 freshly installed through the guarded installer in a pristine session. One snapshot; not a compatibility rate |
| cuVS brute-force top-k (squared Euclidean, inner product) on SDK 0.1.0a11 | **GPU validated, incremental**: 14/14 checks, recall@5 = 1.0 against a float64 reference, in the **same** session as the CuPy run (so not an independent fresh install) |
| `atalla-cuda` `sm_120` library (c898fe2) | built with `nvcc` inside molab on 2026-12-15, 12 CPU + 1 smoke + 7 GPU tests passed on the same binary hash; the exact retrieved bytes passed again. **Experimental, not published**: the build is not bit-reproducible across scratch paths, `cuobjdump` was unavailable, and portability beyond that environment is not audited |

## The isolated RAPIDS worker

The SDK pins Polars 2 and PyArrow 24; the RAPIDS 26.08 CUDA 13 wheels need Polars 1.42 and PyArrow 23. They can never
share an interpreter, so GPU work runs in a **second Python** (`ATALLA_RAPIDS_PYTHON`) that executes one stdlib-only
script (`atalla.engines.rapids_worker`, started with `python -I`). Requests and responses are typed JSON; tables travel
as Parquet in a private work folder and are SHA-256 checked in both directions; the child gets an allowlisted
environment. A GPU result counts only if the response says the device was synchronized. If the worker is unavailable the
SDK falls back **only** when the pipeline allows it, and the step then reports `polars-cpu`, never a GPU backend.
Operations with no exact GPU equivalent (float sums, means, medians, float keys) stay on the CPU on purpose.

The molab first cell of the GPU notebooks (`ATALLA_ENABLE_GPU=1`; 09 on `main`, 10-13, 16 and 18 in `atalla-notebooks#5`) creates that second interpreter from a
hash-pinned requirements file. The observed working set is `rapids-26.08-molab-sm120` (RTX PRO 6000 Blackwell, driver and
runtime CUDA 13.2); it is a profile of what worked once, not a lock file.

An installed package is not evidence of working GPU computation. `atalla capabilities` reports what is
installed and why an engine is unusable. CPU-only mode imports no GPU library.

**RAPIDS and drivers.** RAPIDS 26.08 installed without pins pulled CUDA 13.5 components while the driver
exposed 13.2 (`cudaErrorInsufficientDriver`). Install RAPIDS with versions matching your driver's CUDA level.

A benchmark counts as a GPU result only if cuDF actually ran, results matched the CPU, timing was synchronized,
and the exact library hashes are recorded. The CuPy and cuVS correctness runs above meet the correctness part for their scopes; no GPU speedup is claimed anywhere.

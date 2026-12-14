# Dependencies, inference and what is proven

This page is dated **2026-12-15** and states only what a recorded run or a merged test supports.

## Releases

The latest release is `v0.1.0-alpha.11`. Everything below that is merged to `main` but not released (the chat transport, the Transformers reference engine,
the extra compatibility profiles and notebooks 25 to 34) is **unreleased**; install the release, not `main`, unless you are developing.

## Dependency governance

`atalla.compatibility` plans an install against the *actual* environment with a `pip --dry-run` that treats every installed package as a constraint.
A plan that would change an installed package is **BLOCKED** and installs nothing. Relaxed plans are used only to show *why* something is blocked and are never installable.

On the one live molab snapshot we measured (a single incremental session, not a fresh install):

| Profile | Result |
| --- | --- |
| cuDF, cuML, cuGraph | blocked: they need `numba<0.65`, the environment has 0.68.0 (cuML 26.12 also needs a newer nvJitLink, cuGraph a different pylibraft) |
| cuDF-Polars | blocked: needs `polars<1.43`, the environment has 2.0.0 |
| dask-cuDF | blocked: pandas version caps against pandas 3.0.6 |
| RMM, CuPy, cuVS | already installed; the plan changes nothing |
| vLLM 0.25.1 (official wheel) | blocked: would change 7 installed packages and add 64 |
| RAPIDS together with vLLM | a hard conflict: `numba==0.65.0` against `numba<0.65` |

These are verdicts about that snapshot, not universal claims; re-run the planner (notebook 26) when the environment changes. Atalla never edits the
managed environment, forces an install, or builds a private environment on molab.

## Inference

| Path | Status |
| --- | --- |
| vLLM | **not run** (`INFERENCE_NOT_RUN`). The Atalla-owned build is blocked: cmake, ninja, make, rustc and cargo are missing on molab and the vLLM dependency closure conflicts with the environment |
| Hugging Face Transformers (reference) | `Qwen/Qwen2.5-0.5B-Instruct` at revision `7ae557604adf` answered on an RTX PRO 6000 Blackwell in one notebook session (bf16, deterministic, streaming and cancel checked). It is a **reference**, not vLLM, and one session is not a benchmark |
| `atalla.inference` engine for the reference | merged, tested on the CPU with a fake backend; its provenance is `UNVERIFIED` until it runs on a GPU |
| Studio assistant panel | merged; works against the local runtime. Only a **mocked** engine is wired in, so no real model is served through Studio yet |

## Native SM120 kernels

The `atalla-cuda` library built with nvcc 13.4 and passed 12 CPU, 1 smoke and 7 GPU tests on the same bytes in one session. Two builds in different folders
are not byte-identical; with a fixed path and `strip` they were. That is **experimental**: not published, no loader, one machine.

## molab boundary

molab is an interactive notebook environment. Atalla uses it only to run notebooks you start. There is no tunnel, no served endpoint and no background job;
Studio does not connect to molab as an inference service.

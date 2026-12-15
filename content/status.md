# Dependencies, inference and what is proven

This page is dated **2026-12-15** and states only what a recorded run or a merged test supports.

## Releases

The latest release is `v0.1.0-alpha.11`. Everything below that is merged to `main` but not released (the chat transport, the Transformers reference engine, the native-library loader,
the remote-provider adapter, the extra compatibility profiles and notebooks 25 to 34) is **unreleased**; install the release, not `main`, unless you are developing.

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
| vLLM | **not run** (`INFERENCE_NOT_RUN`). molab lacks cmake, ninja, make, rustc and cargo, and the vLLM dependency closure (`numba==0.65.0`, `apache-tvm-ffi==0.1.9`, `nvidia-cutlass-dsl==4.5.2`, ...) conflicts with the protected environment, so serving needs a separate GPU host. A compile-only SM120 build workflow exists in `atalla-cuda` (manual start, free GitHub-hosted runner, pinned source commit); a compile is not a GPU result |
| Hugging Face Transformers (reference) | `Qwen/Qwen2.5-0.5B-Instruct` at revision `7ae557604adf` answered on an RTX PRO 6000 Blackwell in one notebook session (bf16, deterministic, streaming and cancel checked). It is a **reference**, not vLLM, and one session is not a benchmark |
| `atalla.inference` engine for the reference | the SDK class `TransformersEngine` itself ran the same model on the RTX PRO 6000: 25 of 25 checks (config, refusals, streaming, cancel, VRAM release), from a hash-verified source tree in a separate process of the same live session. Provenance stays `UNVERIFIED`; this is not a wheel validation, not a fresh install and not vLLM |
| Remote serving host | an adapter exists and is **disabled by default** (`NOT_CONFIGURED`): explicit https endpoint and host allowlist, public-address check, no redirects, size and rate limits, credential from a named environment variable. Nothing is served through it yet |
| Studio assistant panel | merged; works against the local runtime. Only a **mocked** engine is wired in, so no real model is served through Studio yet. The suggestion -> preview -> approval -> versioned-save logic is merged and unit-tested; it is not yet wired into the pages |

## Native SM120 kernels

The `atalla-cuda` library built with nvcc 13.4 and passed 12 CPU, 1 smoke and 7 GPU tests on the same bytes in one session. Reproducibility was measured on seven clean builds:
at a **fixed build path**, with controlled flags and `strip --strip-unneeded`, two builds were byte-identical; at three **different paths** the stripped bytes all differed. That is
same-host repeatability, not cross-host reproducibility. The SDK now has a manifest-approved, ELF-inspecting loader (`atalla.native`; the approved list ships empty, loading is opt-in
and fails closed). A deterministic package of the fixed-path build passed 18 of 18 checks through that loader on the RTX PRO 6000 (same session, separate process, not a fresh install),
including a pipeline `dedupe_exact` step equal to the CPU result. The library is **experimental** and unpublished: a second build host, a portability audit and a license review of the
statically linked CUDA runtime are still open.

## molab boundary

molab is an interactive notebook environment. Atalla uses it only to run notebooks you start. There is no tunnel, no served endpoint and no background job;
Studio does not connect to molab as an inference service.

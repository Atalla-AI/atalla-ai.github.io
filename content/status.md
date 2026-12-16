# Dependencies, inference and what is proven

This page is dated **2026-12-16** and states only what a recorded run or a merged test supports.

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

The Atalla build installs beside molab's packages without changing any of them (47 packages added). It uses the Triton attention backend only: no FlashAttention, FlashInfer or FlashMLA.
Beside a loaded vLLM model, cuDF, cuML, cuGraph, cuVS, Dask-cuDF, cuDF-Polars, RMM and CuPy passed 15/15 checks from a separate pinned overlay run in a worker process.
The table under Dependency governance is the 2026-12-15 plan for installing the **official** packages into the environment itself.

| Path | Status |
| --- | --- |
| vLLM 0.25.1, Atalla Triton-only build | **ran** on an RTX PRO 6000 Blackwell in two molab sessions with `Qwen/Qwen2.5-0.5B-Instruct`: FP16 16/16 engine checks, BF16 15/16 (two next tokens tie exactly in BF16, so batch order picks one), local chat API 8/8. Experimental alpha, published on [Hugging Face](https://huggingface.co/waqasm86/Atalla-AI) with SDK 0.1.0a14; not a GitHub release |
| Hugging Face Transformers (reference) | `Qwen/Qwen2.5-0.5B-Instruct` at revision `7ae557604adf` answered on an RTX PRO 6000 Blackwell in one notebook session (bf16, deterministic, streaming and cancel checked). It is a **reference**, not vLLM, and one session is not a benchmark |
| `atalla.inference` engine for the reference | the SDK class `TransformersEngine` itself ran the same model on the RTX PRO 6000: 25 of 25 checks (config, refusals, streaming, cancel, VRAM release), from a hash-verified source tree in a separate process of the same live session. Provenance stays `UNVERIFIED`; this is not a wheel validation, not a fresh install and not vLLM |
| Remote serving host | an adapter exists and is **disabled by default** (`NOT_CONFIGURED`): explicit https endpoint and host allowlist, public-address check, no redirects, size and rate limits, credential from a named environment variable. Nothing is served through it yet |
| Studio assistant panel | the static build in a headless browser drove the local runtime and the real vLLM engine on the GPU: 9/9 checks, including a user-approved profile verified by cuDF |

The upstream Triton attention tests at the built commit, all 7747 cases: 6726 passed, 706 skipped, 314 failed (290 on the tensor-descriptor path, which the SDK turns off; 24 NVFP4
reshape cases) and one file did not import (the diffkv backend is untested). One GPU model on one provider; no independent rebuild and no legal license review.

## Native SM120 kernels

The `atalla-cuda` library built with nvcc 13.4 and passed 12 CPU, 1 smoke and 7 GPU tests on the same bytes in one session. Reproducibility was measured on seven clean builds:
at a **fixed build path**, with controlled flags and `strip --strip-unneeded`, two builds were byte-identical; at three **different paths** the stripped bytes all differed. That is
same-host repeatability, not cross-host reproducibility. The SDK now has a manifest-approved, ELF-inspecting loader (`atalla.native`; the approved list ships empty, loading is opt-in
and fails closed). A deterministic package of the fixed-path build passed 18 of 18 checks through that loader on the RTX PRO 6000 (same session, separate process, not a fresh install),
including a pipeline `dedupe_exact` step equal to the CPU result. The library is **experimental** and unpublished: a second build host, a portability audit and a license review of the
statically linked CUDA runtime are still open.

## molab boundary

molab is an interactive notebook environment. Atalla uses it only to run code you start. There is no tunnel and no served endpoint; Studio does not connect to molab as an inference service.
Studio does not connect to molab as an inference service.

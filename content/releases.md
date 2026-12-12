# Release notes

## 0.1.0a4 (candidate, `Atalla-AI/atalla#5`, not merged, not released)

- RAPIDS worker (still experimental): `profile` (the CPU profile cross-verified on the GPU, with the verified and
  CPU-only fields named in the evidence), `aggregate` (count/min/max/n_unique and integer sum; float sum, mean and median
  are refused, not approximated), bounded exact lexical Jaccard on CuPy, cuVS brute-force top-k checked against a
  float64 NumPy reference, and explicit diagnostics for cuDF-Polars, Dask-cuDF, RMM, cuML and cuGraph.
- `verify_manifest(strict=True)` release gate and `scripts/verify_release_tag.py`: a release tag must be on `main` and
  its commit must have passing checks. Nothing is tagged or published.
- All of the above is tested on the CPU against a fake worker (protocol tests). **No operation has run on a GPU.**

## 0.1.0a3 (merged, not released)

- The isolated RAPIDS worker: a separate RAPIDS interpreter runs a stdlib-only script over Parquet files, with a typed
  JSON protocol, SHA-256 checks in both directions and an allowlisted environment. Never run on a GPU.

## 0.1.0a2 (prepared, not released)

- Pull request `Atalla-AI/atalla#3`: manifest verification rejects path traversal, profile output masks PII,
  the unvalidated `gpu` extra is removed, CI builds and smoke-tests the wheel and sdist.
- A manual GitHub-only pre-release workflow exists; nothing has been tagged or published.

## 0.1.0a1 (unreleased)

- SDK, CLI, local runtime, MCP server and six agent skills.
- Pipeline specification with cleaning, deduplication, redaction, splitting, RAG and
  fine-tuning preparation, manifests and reports.
- Experimental `sm_120` kernels with a CPU reference.
- Sixteen numbered notebooks: 00-08 a frozen historical molab export, 09-15 plain Python 3.13 (see Notebooks).

Known gaps: no PyPI package (GitHub only, by design), no complete GPU validation, no GPU benchmark, no hosted service.

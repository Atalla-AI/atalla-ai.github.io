# Dependency compatibility

Atalla treats "will these GPU packages work in this environment?" as a question with separate, honestly labelled answers. This page says which
answers exist today. **No GPU validation of any profile exists yet.**

## Status vocabulary

| Word | Meaning |
| --- | --- |
| implemented | the code exists on `main` |
| CPU-tested | tests pass on CPU runners (this says nothing about GPU hardware) |
| metadata-compatible | pip's resolver plus the Atalla verifier found a plan that changes no installed package, for one exact environment at one moment |
| GPU-validated | a founder-run GPU notebook produced admissible evidence for that exact profile and environment. **None today** |
| blocked | the plan conflicts with the environment's own pins (with the chain that blocks it) |

## Profiles (`atalla env profiles`)

| Profile | Channel | Evidence |
| --- | --- | --- |
| `cpu` | validated (CPU CI) | CPU tests only |
| `molab-native-cupy` | candidate | metadata dry run on an emulated copy of the molab baseline; never run on a GPU |
| `molab-native-cuvs` | candidate | same; needs the coordinated RMM/RAFT 26.6 stack |
| `full-rapids` | blocked | cuDF, cuDF-Polars, Dask-cuDF, cuML, cuGraph conflict with the baseline's Polars/PyArrow/pandas caps and torch's `nvjitlink` pin; support is **kept**, not removed |
| `native-sm120-experimental` | experimental | no promotion without same-binary hashes and a GPU run |

`stable` is empty until a GPU profile has matching evidence.

## Metrics (never mixed)

| Metric | Value | Scope |
| --- | --- | --- |
| A safe-plan classification | 28/28 frozen scenarios | planner decisions on synthetic metadata |
| B workload readiness (metadata) | 3/10 overall; minimal native 3/3; full RAPIDS 0/7 | pip dry run on an emulated baseline; blocked workloads stay in the denominator |
| C real GPU first-attempt success | no qualifying attempts | needs at least 20 cases over at least 3 fresh snapshots |

The 90% target applies to C. Historical successful RAPIDS probes (an isolated environment) do not count as validation of the SDK.

## What you do on molab

1. `20-molab-environment-inventory`: stdlib only, works before anything is installed. Download its evidence ZIP.
2. `21-molab-dependency-plan`: dry-run plans per profile (set `ATALLA_ALLOW_INSTALL=1` once to add the SDK).
3. Then the operation notebooks, separately and in order: `10`, `12`, `13`, and `11` for cuVS; keep each evidence ZIP.
4. `22-molab-compatibility-drift` when the environment may have changed.

## Monitoring limits

GitHub Actions scans PyPI, the NVIDIA package index and GitHub releases daily (critical packages) and weekly (the 384-package baseline) and files at most
five deduplicated issues per run. Schedules are best effort. Nothing observes molab between the snapshots you upload, and Dependabot cannot see molab's
preinstalled packages. A metadata finding never promotes a GPU profile.

## What a plan can and cannot say

A plan is checked as a whole before anything is installed: the full requirement graph including extras and markers evaluated for the **target**
environment, wheel Python ABI and platform tags, SHA-256 hashes, allowed index hosts, yanked releases, and every package already installed. Unknown
metadata is never treated as proof. A plan that is `ACCEPT` is valid for that environment fingerprint only and is rechecked immediately before any install.

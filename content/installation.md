# Installation

Requires Python 3.13. Atalla is distributed **only from GitHub** (`Atalla-AI/atalla`); there is no PyPI,
TestPyPI or other package index release.

```bash
python3.13 -m pip install \
  https://github.com/Atalla-AI/atalla/releases/download/v0.1.0-alpha.14/atalla_ai-0.1.0a14-py3-none-any.whl
python3.13 -m atalla doctor
```

This is the GitHub pre-release **v0.1.0-alpha.14** (`0.1.0a14`, commit `706cbe65328e14b70839e85b2e29fca7e5984d8d`). It installs the SDK and its
dependencies into the current Python; use your own environment tooling if you want isolation. Linux is the only platform the project tests.
No GPU, CUDA toolkit or Docker is needed.

| Asset | SHA-256 |
| --- | --- |
| `atalla_ai-0.1.0a14-py3-none-any.whl` | `d041586130d88a8a01eb1f9545caa950ebeeeb630910900d6534382e846310ff` |
| `atalla_ai-0.1.0a14.tar.gz` | `924b14c311a9ed47e9df95bd600162ae5e4b5cca5c02ce492dec01aaf5ed71e6` |
| `release-manifest.json` | `cc08eaf9224520ad97a032ceae274aeabe9b41782c592f61bfd9ab82eac74814` |
| `release-descriptor.json` | `50ae6ab05daedb656a3aa85cf3e57bfb524e243a6d147da66af1aa872a6620ee` |
| `release-validation.json` | `014f20c455a9dc024d4f715b8b7e898af52278e9ffebc577423b0fb82c9f70a7` |
| `compatibility-profiles.json` | `79019f24356cba043f2a3524a1fb6eb68f683907882ac313f9cfcf05b6cbe5f5` |
| `SHA256SUMS` | `be2132e56678764bf18d328bfe69aa82fb88b8083bdfd89649776f4237a90464` |

Check a download against the release's `SHA256SUMS` (`sha256sum -c SHA256SUMS`). The release workflow also creates a GitHub build attestation;
verify it with `gh attestation verify <wheel> -R Atalla-AI/atalla` (needs a GitHub CLI release that ships `gh attestation`; the attestation's SLSA statement names the wheel and sdist digests above, the `release.yml` workflow on `main` and commit `706cbe6`). The hashes bind the files to the pinned descriptor; they are not a signature.

## Which version is this?

| Item | State |
| --- | --- |
| `0.1.0a14` | Current. Fixes wrong GPU aggregation results in a13 and the review findings of 2026-12-17; adds the vLLM inference engine and chat transport. **Verified on an RTX PRO 6000 Blackwell (SM120) on molab** from the published Hugging Face revision: engine FP16 16/16, BF16 15/16, chat API 8/8, RAPIDS beside vLLM 15/15, notebooks 09/10/11/12/16/18 under this release identity. One GPU model; not a compatibility rate. **Known limitation (atalla#10):** the dependency dry run can run the build backend of a transitive direct-URL source dependency; fixed in the unreleased `0.1.0a15` |
| `0.1.0a13`, `0.1.0a12` | Hugging Face only, not GitHub releases. a13 has a GPU aggregation defect: use a14 |
| `0.1.0a11` | Released earlier. Adds the fixes found by the first real GPU runs: GPU Jaccard (CuPy sparse dtype) and the cuVS import on molab (NVIDIA libraries loaded by path). **Verified on a real NVIDIA RTX PRO 6000 Blackwell (SM120) in a molab session**: notebook 23 (CuPy: exact deduplication, Jaccard) and notebook 24 (cuVS brute-force search) passed against CPU references with worker evidence. One session, one environment snapshot: this is not a compatibility rate |
| `0.1.0a10` | Never released (its tag was pushed; the release attempt was blocked by the tag verifier counting an earlier failed attempt); its content ships in a11 |
| `0.1.0a9` | Released; GPU Jaccard fixed, but cuVS still could not load `libnvrtc` on molab (fixed in a11) |
| `0.1.0a8` | First GitHub release: the compatibility engine (`atalla env ...`), the isolated RAPIDS worker operations and verified release identity. CPU only; the first GPU run of it found the defects fixed later |
| `0.1.0a7` | Never released. Its tag was pushed but the release workflow stopped at its own tag check before building anything; the tag is not reused |
| earlier | `0.1.0a1`-`0.1.0a6` were commit-pinned merges only; no release or tag exists for them |

## In molab

The notebooks install nothing by default. Notebook 21 verifies this exact wheel against its pinned descriptor and, only after you set
`ALLOW_SDK_INSTALL = True`, runs `pip install --no-deps --require-hashes` in molab's existing Python 3.13 and checks that exactly one
distribution was added. See the molab guide in the notebooks repository.

Development installs from a commit (`pip install "atalla-ai @ git+https://github.com/Atalla-AI/atalla@<40-hex commit>"`) still work; the
notebooks accept them only with `ATALLA_SDK_REF` set.

## Using the GitHub CLI

Plain `gh pr view` can fail with *"Projects (classic) is being deprecated"*. That is a GitHub API change, not a
project problem. Ask for explicit fields or use the REST API instead:

```bash
gh pr view 3 --repo Atalla-AI/atalla --json state,headRefOid,mergeable
gh api repos/Atalla-AI/atalla/pulls/3 --jq '{state,merged,head:.head.sha}'
gh pr checks 3 --repo Atalla-AI/atalla
```

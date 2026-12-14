# Installation

Requires Python 3.13. Atalla is distributed **only from GitHub** (`Atalla-AI/atalla`); there is no PyPI,
TestPyPI or other package index release.

```bash
python3.13 -m pip install \
  https://github.com/Atalla-AI/atalla/releases/download/v0.1.0-alpha.11/atalla_ai-0.1.0a11-py3-none-any.whl
python3.13 -m atalla doctor
```

This is the GitHub pre-release **v0.1.0-alpha.11** (`0.1.0a11`, commit `bc0e581da5c60dff10aebf4ae7ce8b3ae9bbb392`). It installs the SDK and its
dependencies into the current Python; use your own environment tooling if you want isolation. Linux is the only platform the project tests.
No GPU, CUDA toolkit or Docker is needed.

| Asset | SHA-256 |
| --- | --- |
| `atalla_ai-0.1.0a11-py3-none-any.whl` | `42b4eb6be38126efdf21c46e6f4cc03887a561f5bdb07ea3135e5eae47ab0d96` |
| `atalla_ai-0.1.0a11.tar.gz` | `2f8de681f693fea5b2691a07876d0e0997a993223d8c69c8ed318431c93be221` |
| `release-manifest.json` | `95f6a38af40e64a84f78fb27fb4436f259f63138b9b172aa2be62973d7ae0643` |
| `release-descriptor.json` | `bef4d5cf59ab7fc15c246819fc757056263c30c647cbef6cb6d6001cbb94f88d` |
| `release-validation.json` | `647dec34604197d7c2df2ddc225c78af9e466be48b7b7955221e8d2a7804089f` |
| `compatibility-profiles.json` | `7f1728318a39d83e9ad868653e2fe9c50b496b420232aa61f8e81e6c8408cbc8` |
| `SHA256SUMS` | `0dd8f0cd59f2e4fc2851e21387a897f1ecbffb2188677c91a3e74a17e1c00fbe` |

Check a download against the release's `SHA256SUMS` (`sha256sum -c SHA256SUMS`). The release workflow also creates a GitHub build attestation;
verify it with `gh attestation verify <wheel> -R Atalla-AI/atalla` (needs a GitHub CLI release that ships `gh attestation`; the attestation's SLSA statement names the wheel and sdist digests above, the `release.yml` workflow on `main` and commit `bc0e581`). The hashes bind the files to the pinned descriptor; they are not a signature.

## Which version is this?

| Item | State |
| --- | --- |
| `0.1.0a11` | Current. Adds the fixes found by the first real GPU runs: GPU Jaccard (CuPy sparse dtype) and the cuVS import on molab (NVIDIA libraries loaded by path). **Verified on a real NVIDIA RTX PRO 6000 Blackwell (SM120) in a molab session**: notebook 23 (CuPy: exact deduplication, Jaccard) and notebook 24 (cuVS brute-force search) passed against CPU references with worker evidence. One session, one environment snapshot: this is not a compatibility rate |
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

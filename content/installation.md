# Installation

Requires Python 3.13. Atalla is distributed **only from GitHub** (`Atalla-AI/atalla`); there is no PyPI,
TestPyPI or other package index release.

```bash
python3.13 -m pip install \
  https://github.com/Atalla-AI/atalla/releases/download/v0.1.0-alpha.8/atalla_ai-0.1.0a8-py3-none-any.whl
python3.13 -m atalla doctor
```

This is the GitHub pre-release **v0.1.0-alpha.8** (`0.1.0a8`, commit `ccde6fac37b7db810cdaf9bf3c592b69c679e921`). It installs the SDK and its
dependencies into the current Python; use your own environment tooling if you want isolation. Linux is the only platform the project tests.
No GPU, CUDA toolkit or Docker is needed.

| Asset | SHA-256 |
| --- | --- |
| `atalla_ai-0.1.0a8-py3-none-any.whl` | `884b80373c56f139330a72e0d8cc66da5757e73aac1d41390ed85c524e152a3d` |
| `atalla_ai-0.1.0a8.tar.gz` | `7bdc24925d2c6475e405341706b20d3926c10e88e2b40a92be9e39ec74d77574` |
| `release-manifest.json` | `7a4f58a06941dadff46d7f0b94ff51336a1ca34545f95893f0e38b013dba50ed` |
| `release-descriptor.json` | `538cfcd75e9f4ac469e61db29c0580e4781ec58b0eff0ce62f65dbc9227ac174` |

Check a download against the release's `SHA256SUMS` (`sha256sum -c SHA256SUMS`). The release workflow also creates a GitHub build attestation;
verify it with `gh attestation verify <wheel> -R Atalla-AI/atalla`. The hashes bind the files to the pinned descriptor; they are not a signature.

## Which version is this?

| Item | State |
| --- | --- |
| `0.1.0a8` | First GitHub release: the compatibility engine (`atalla env ...`: inventory, plan verifier, dry-run resolver with a modeled mode, upstream scanner, guarded install), the isolated RAPIDS worker operations and verified release identity. CPU tests and CI pass; **no GPU run of any of it exists** |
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

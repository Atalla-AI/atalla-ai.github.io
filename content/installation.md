# Installation

Requires Python 3.13. Atalla is distributed **only from GitHub** (`Atalla-AI/atalla`); there is no PyPI,
TestPyPI or other package index release.

```bash
python3.13 -m pip install --target ./.deps \
  "atalla-ai @ git+https://github.com/Atalla-AI/atalla@02dab7b8f3e6d30d328ec83e939c9c99029e6163"
export PYTHONPATH=$PWD/.deps
python3.13 -m atalla doctor
```

`--target` keeps the packages in one folder and leaves system Python untouched. Always install a **full
40-character commit**: branch and tag names move, and the notebooks refuse anything else.
Linux is the only platform the project tests. No GPU, CUDA toolkit or Docker is needed.

## Which version is this?

| Item | State |
| --- | --- |
| Commit above | `0.1.0a4` **candidate** from `Atalla-AI/atalla` pull request 5 (not merged): the isolated RAPIDS worker operations, the strict manifest gate and the release-tag check. It is the commit the notebooks and the Firebase API are pinned to. CPU tests pass; no GPU run of the new operations exists |
| `0.1.0a3` | merged to `main` (merge commit `ef59ba90eef95f3d0391e349c5d8f310ecded8f0`): the first isolated RAPIDS worker (`filter`, `dedupe_exact`); never run on a GPU |
| earlier | `0.1.0a1`/`0.1.0a2` content is included in both |
| GitHub release | none exists. A manual, GitHub-only pre-release workflow is prepared and has not been run |

When the candidate pull request is merged, this page will pin its merge commit.

## Verifying what you installed

The notebooks 09-13 check the installed SDK before running any of its code: the importable `atalla` must be
the file recorded by the `atalla-ai` metadata (including file hashes), and a requested commit must match the
installed VCS record. A plain wheel runs in compatibility mode but is reported as *not* commit-verified.
These are local consistency checks, not signatures.

## Using the GitHub CLI

Plain `gh pr view` can fail with *"Projects (classic) is being deprecated"*. That is a GitHub API change, not a
project problem. Ask for explicit fields or use the REST API instead:

```bash
gh pr view 3 --repo Atalla-AI/atalla --json state,headRefOid,mergeable
gh api repos/Atalla-AI/atalla/pulls/3 --jq '{state,merged,head:.head.sha}'
gh pr checks 3 --repo Atalla-AI/atalla
```

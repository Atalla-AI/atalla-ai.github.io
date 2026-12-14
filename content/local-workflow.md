# Local workflow: Zed, Claude and a paired molab GPU

Edit and review source on your own computer; run only bounded, interactive GPU stages in a notebook **you** opened on molab.
Nothing here keeps a GPU alive or runs unattended.

## What is persistent and what is not

| Persistent (versioned source, safe to reuse) | Temporary (per session, you provide) |
| --- | --- |
| project skills, helper scripts, Zed tasks, instruction files | the molab GPU session itself |
| the reviewed notebook candidate and its checksums | the pairing token and notebook id |
| evidence verification tools | any claim about a GPU result: re-validate every session |

## Setup (once)

1. Install Zed and the Claude CLI; in Zed open the project folder, open the Agent Panel, install **Claude Agent** from the ACP Registry and run `/login` in a Claude Agent thread. Zed Skills are not applied to external agents; Claude Agent reads `CLAUDE.md` and `.claude/skills` itself. If you prefer, run `claude` in a Zed terminal thread instead.
2. Project skills (one folder each with a `SKILL.md`): molab pairing, GPU validation, CUDA SM120, dependency guard, notebook development, release engineering, evidence audit, Studio integration. A sync tool copies the canonical, credential-free sources into your workspace and records a lock file; `check` reports drift and refuses to overwrite local edits.
3. Zed tasks are manual and read-only or CPU-only: CPU checks, pair status/preflight, evidence-manifest verification, skills drift check. None runs on save or opens a GPU.

## Pairing lifecycle (official `marimo pair`)

1. In molab choose a GPU and open your notebook. **Actions > Pair an agent** copies a command with a URL, a notebook id and a token.
2. Store the token in a file outside every repository (directory mode 0700, file mode 0600). The helper refuses weaker modes, symlinks and non-molab hosts, and never puts the token on a command line.
3. `marimo pair list` must show the notebook; run the read-only preflight (GPU, compute capability, memory, interpreter, glibc, compilers, installed GPU packages). A different GPU or a missing one stops the GPU scope.
4. Run one stage at a time. Stage A bootstraps only the hash-pinned SDK wheel and prints a fresh dependency plan. The GPU install opt-in (stage B) is refused unless stage A produced an `ACCEPT` plan. When the session ends or the token expires, pair again; the project never retries in a loop.

## Evidence semantics

- `GPU_VALIDATED` needs Atalla's own worker to report the GPU backend, the device, a synchronization and the same interpreter, and every result must equal an independent CPU reference. A package smoke test or a resolver result is never that.
- Fresh, incremental and same-session runs are labeled. Check counts are not workload counts. One session is not a compatibility rate, and none is claimed.
- Evidence is verified from the right directory: a checksum manifest lists names relative to its own folder (for example `raw/`), so verifying from the wrong directory reports every file "missing", which is a path error, not corruption.

## Hardware and limits

Measured on the validated session: RTX PRO 6000 Blackwell Server Edition (compute capability 12.0, about 96 GB), driver 595.71, CUDA compiler 13.4, CPython 3.13, glibc 2.41, gVisor. No `cmake` or `cuobjdump`. io_uring (Sirius), multi-GPU/NCCL, privileged operations and profilers are not attempted. Initial workloads stay small (about 256 MiB GPU, 512 MiB host) and grow only after correctness.

## Native CUDA artifacts

A native `sm_120` library has been built and tested inside molab, but **no native artifact is published**. When one is, it will be a separate, versioned, experimental asset with its hash, source commit, build recipe, glibc floor and evidence scope, never a replacement for the pure-Python wheel.

# Troubleshooting

| Symptom | What to do |
| --- | --- |
| `No module named atalla` | set `PYTHONPATH` to your `--target` folder |
| Notebook says `DEPENDENCY_BLOCKED` | read the code: `SDK_NOT_IMPORTABLE` (install), `SDK_SHADOWED` (another `atalla` is first on the path), `SDK_REF_INVALID` (use a full 40-character commit), `SDK_PROVENANCE_*` (not the requested commit) |
| `cudaErrorInsufficientDriver` after installing RAPIDS | the CUDA runtime is newer than the driver; reinstall with pinned matching versions |
| `gh pr view` prints a Projects (classic) error | use `gh pr view N --json state,headRefOid` or `gh api repos/OWNER/REPO/pulls/N` |
| An engine is not usable | `atalla capabilities --json` gives the reason |
| Studio says "Permission refused" | open the link printed by `runtime serve`; tokens change each start |
| Studio says offline | start the runtime; the address must be loopback |
| Export refused: file exists | choose a new path |
| SQL refused | only one read-only `SELECT` over registered tables |
| `GLIBC_x.y not found` loading `atalla-cuda` | rebuild on this distribution |
| Out of memory | data is processed in memory; use a smaller sample |

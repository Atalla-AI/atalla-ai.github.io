# Troubleshooting

| Symptom | What to do |
| --- | --- |
| `No module named atalla` | set `PYTHONPATH` to your `--target` folder |
| An engine is not usable | `atalla capabilities --json` gives the reason |
| Studio says "Permission refused" | open the link printed by `runtime serve`; tokens change each start |
| Studio says offline | start the runtime; the address must be loopback |
| Export refused: file exists | choose a new path |
| SQL refused | only one read-only `SELECT` over registered tables |
| `GLIBC_x.y not found` loading `atalla-cuda` | rebuild on this distribution |
| Out of memory | data is processed in memory; use a smaller sample |

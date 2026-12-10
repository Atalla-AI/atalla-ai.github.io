# GPU support

| Path | Status |
| --- | --- |
| DuckDB, Polars, PyArrow on CPU | tested |
| cuDF adapter | experimental, **not run on a GPU** |
| Sirius adapter | experimental, **not run on a GPU** |
| `atalla-cuda` `sm_120` kernels | compiles in CI, **not run on a GPU** |
| cuVS similarity | notebook only, **not run on a GPU** |

An installed package is not evidence of working GPU computation. `atalla capabilities`
reports what is installed and why an engine is unusable. CPU-only mode imports no GPU
library.

Evidence will be published here only after a recorded run, with hardware class, driver,
library versions and correctness checks.

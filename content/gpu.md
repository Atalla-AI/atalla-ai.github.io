# GPU support

| Path | Status |
| --- | --- |
| DuckDB, Polars, PyArrow on CPU | tested |
| cuDF adapter | experimental; **no recorded GPU result**. The only 08 run had `cudf: null` and no GPU |
| Sirius adapter | experimental; blocked on molab by `io_uring` (`BLOCKED_IO_URING`) |
| `atalla-cuda` `sm_120` kernels | built and **12 tests passed once** on a RTX PRO 6000 Blackwell (molab, 2026-12-12), but against a different binary than the one built; **experimental, unvalidated** |
| cuVS similarity | notebook only; no recorded GPU run |

An installed package is not evidence of working GPU computation. `atalla capabilities` reports what is
installed and why an engine is unusable. CPU-only mode imports no GPU library.

**RAPIDS and drivers.** RAPIDS 26.08 installed without pins pulled CUDA 13.5 components while the driver
exposed 13.2 (`cudaErrorInsufficientDriver`). Install RAPIDS with versions matching your driver's CUDA level.

A benchmark counts as a GPU result only if cuDF actually ran, results matched the CPU, timing was synchronized,
and the exact library hashes are recorded. Nothing published here meets that bar yet.

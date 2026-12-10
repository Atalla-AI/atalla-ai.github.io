# Installation

Requires Python 3.13. The alpha is installed from source.

```bash
python3.13 -m pip install --target ./.deps \
  "atalla-ai @ git+https://github.com/Atalla-AI/atalla@ca2f42e6a4b8d12efd8030bc15646df032007579"
export PYTHONPATH=$PWD/.deps
python3.13 -m atalla doctor
```

`--target` keeps the packages in one folder and leaves system Python untouched.
Linux is the only platform the project tests.

No GPU, CUDA toolkit or Docker is needed.

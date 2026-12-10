# Installation

Requires Python 3.13. The alpha is installed from source.

```bash
python3.13 -m pip install --target ./.deps \
  "atalla-ai @ git+https://github.com/Atalla-AI/atalla@16c649dc0719c4b35e2e1abad8d844fdfd304b6c"
export PYTHONPATH=$PWD/.deps
python3.13 -m atalla doctor
```

`--target` keeps the packages in one folder and leaves system Python untouched.
Linux is the only platform the project tests.

No GPU, CUDA toolkit or Docker is needed.

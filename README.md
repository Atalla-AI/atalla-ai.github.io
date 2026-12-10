# Atalla documentation

Source of the Atalla documentation site.

```bash
python3.13 -m pip install --target ./.deps -r requirements.txt
PYTHONPATH=.deps python3.13 build.py   # writes site/, fails on broken links
```

Pages deploys when `main` changes.

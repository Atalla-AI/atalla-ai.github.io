# Hugging Face

Optional (`huggingface_hub` required), and never automatic. Not exercised against the
live service by this project's tests.

```python
from atalla.storage import huggingface

huggingface.upload(["cleaned.parquet"], "you/private-dataset", confirm=True)
huggingface.download("you/private-dataset", "cleaned.parquet", "<commit>", "in.parquet",
                     expected_sha256="...")
```

Uploads require `confirm=True` and a private dataset repository. Downloads need a pinned
revision. Keep tokens out of code, notebooks and browsers.

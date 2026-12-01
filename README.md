# Phase 4.2 Django projects

The `phase4.2` folder contains the `Django_Examples` and `NetPulse_Django`
projects. Each project has its own `requirements.txt` and SQLite database.
Local virtual environments and databases are not included.

Before running either project, set a private `DJANGO_SECRET_KEY` environment
variable. For local development, generate one with:

```bash
export DJANGO_SECRET_KEY="$(python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())')"
```

Install the project's requirements in a virtual environment before generating
the key. Keep the key stable between runs and never commit it. For production,
use secure deployment settings and a securely stored key.

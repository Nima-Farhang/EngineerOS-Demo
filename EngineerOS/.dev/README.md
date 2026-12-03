# Local development setup

From the repository root:

```sh
python EngineerOS/.dev/setup_dev.py
python EngineerOS/.dev/setup_dev.py --check
```

The setup creates an isolated virtual environment in `.dev/.venv` and verifies
Python, SQLite and pip consistency. It is repeatable and requires no credentials
or network access. Python 3.10+ with SQLite 3.37+ is required; Python 3.12 is
recommended. The requirements file documents the intentionally empty external
dependency set.

Use `EngineerOS/.dev/.venv/bin/python` on Linux/macOS or
`EngineerOS\.dev\.venv\Scripts\python.exe` on Windows in place of `python`.
The virtual environment is ignored by Git. Keep it local.

This command does not run project tests, change sample source, or deploy anything.
The human can run the explorer smoke tests separately:

```sh
python -m unittest discover -s EngineerOS/scripts/tests -v
```

"""Prepare an isolated local Python environment; no service connections."""
import argparse
import os
import subprocess
import sys
from pathlib import Path

DEV = Path(__file__).resolve().parent
VENV = DEV / ".venv"
PYTHON = VENV / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def healthy():
    return PYTHON.is_file() and subprocess.run(
        [str(PYTHON), "-m", "pip", "check"]
    ).returncode == 0 and subprocess.run(
        [str(PYTHON), "-c", "import sqlite3, unittest; assert sqlite3.sqlite_version_info >= (3, 37)"]
    ).returncode == 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Report only; change nothing")
    args = parser.parse_args()
    if sys.version_info < (3, 10):
        print("Python 3.10 or newer required")
        return 1
    if healthy():
        print("Development environment ready:", PYTHON)
        return 0
    if args.check:
        print("Environment missing or unhealthy")
        return 1
    if not PYTHON.is_file():
        subprocess.run([sys.executable, "-m", "venv", str(VENV)], check=True)
    # The demo has no external dependencies; no package download is needed.
    if not healthy():
        print("Environment unhealthy; inspect or recreate it manually")
        return 1
    print("Development environment ready:", PYTHON)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

**pypi-name-checker** — a published PyPI tool (v1.0.0, MIT, by After Dark Systems) that checks whether a package name is available on PyPI, npm, and GitHub, with popularity details (downloads/stars) and alternative-name suggestions. Usable as a CLI (`pypi-check` / `name-check`) or as a Python library (`from pypi_name_checker import NameChecker`).

## Commands

```bash
pip install -e .                        # install for development (Python >=3.8; deps: requests, rich)
./publish-python-package.sh test        # publish to TestPyPI
./publish-python-package.sh prod X.Y.Z  # publish to PyPI (also bump version in setup.py)
pypi-check <name> [--suggest]           # run the CLI after install
```

There is no test suite or linter configured in this repo.

## Architecture

`src/` layout with two modules in `src/pypi_name_checker/`:

- `checker.py` — core logic. `NameChecker` queries the PyPI, npm, and GitHub APIs in parallel via `ThreadPoolExecutor` and returns a `CheckResult` dataclass (per-platform availability, URLs, downloads/stars, `is_fully_available`, `available_count`). Also generates alternative-name suggestions when a name is taken.
- `cli.py` — argparse CLI with `rich` table/panel output. Both console entry points (`pypi-check`, `name-check`) map to `cli:main`.

Packaging is `setup.py`-driven (setuptools); `pyproject.toml` only declares the build backend. Version, dependencies, and entry points live in `setup.py`.

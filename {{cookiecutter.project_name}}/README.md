# {{ cookiecutter.project_name }}

{{ cookiecutter.description }}

## Setup

```sh
make sync
make help
```

Commit `uv.lock`: it pins every dependency version. Run `make sync` after pulling,
and in CI. Run `make upgrade` when you want newer versions.

## Usage

```sh
make format lint             # fix and reformat, including marimo check --fix
make check test
make main ARGS="--check"
make new NAME=scratch
make notebooks                # open notebooks/ in the browser
make edit NOTEBOOK=notebooks/scratch.py
make run APP=notebooks/apps/dashboard.py PORT=2718
```

- Run the CLI without syncing the project: `uvx --from . {{ cookiecutter.cli_name }} --check`
- Run a one-off tool: `uvx <tool>`
- Run a standalone PEP 723 script: `uv run scripts/example.py`

Business logic lives in `src/{{ cookiecutter.package_name }}/`. The marimo `make` targets keep config,
cache and state under `var/marimo/`; running `marimo` directly does not.

`notebooks`, `edit` and `run` use the first free port from 2718 unless `PORT` is set.

# sample-py

Cookiecutter template for new Python projects: uv, ruff, ty, pytest and marimo.

## Create a project

```sh
uvx cookiecutter /path/to/sample-py
```

Cookiecutter asks for the names, then installs dependencies with `uv sync`.
Requires `uv` and `make`.

## Change the template

Edit the files under `{{cookiecutter.project_name}}/`, then run `make test` to
generate projects from it and check them.

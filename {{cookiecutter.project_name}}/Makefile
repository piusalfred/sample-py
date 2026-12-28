PROJECT_ROOT := $(abspath $(dir $(lastword $(MAKEFILE_LIST))))

export UV_PROJECT_ENVIRONMENT := $(PROJECT_ROOT)/.venv
export MARIMO_SERVER_SKIP_UPDATE_CHECK := 1

# Empty lets marimo take the first free port from 2718 up.
PORT ?=
NOTEBOOK ?= notebooks/eda.py
APP ?= notebooks/apps/dashboard.py
ARGS ?=
NAME ?=

SRC_PATH := PYTHONPATH="$(PROJECT_ROOT)/src"
# marimo follows the XDG variables. They are set after `uv run` so that only
# marimo sees them and uv keeps using its normal cache.
MARIMO_HOME := $(PROJECT_ROOT)/var/marimo
MARIMO := $(SRC_PATH) uv run env \
	XDG_CONFIG_HOME="$(MARIMO_HOME)/config" \
	XDG_CACHE_HOME="$(MARIMO_HOME)/cache" \
	XDG_STATE_HOME="$(MARIMO_HOME)/state" \
	marimo

PORT_FLAG = $(if $(PORT),--port $(PORT))

.DEFAULT_GOAL := help
.PHONY: help sync upgrade lint format check test main notebooks edit run new

help: ## Show this help
	@grep -hE '^[a-z]+:.*## ' $(MAKEFILE_LIST) | awk -F':.*## ' '{printf "  %-9s %s\n", $$1, $$2}'

sync: ## Install exactly what uv.lock records; fail if it is out of date
	uv sync --locked

upgrade: ## Upgrade all dependencies in uv.lock, then check and test
	uv lock --upgrade
	uv sync --locked
	$(MAKE) check test

lint: ## Fix lint issues (ruff, marimo)
	$(MARIMO) check --fix notebooks
	uv run ruff check --fix

format: ## Format code and notebooks (marimo, ruff)
	$(MARIMO) check --fix notebooks
	uv run ruff format

check: ## Lint, check formatting and type-check
	uv run ruff check
	uv run ruff format --check
	uv run ty check

test: ## Run the tests
	uv run pytest

main: ## Run the CLI (ARGS="--check")
	$(SRC_PATH) uv run python -m {{ cookiecutter.package_name }}.main $(ARGS)

notebooks: ## Browse and edit notebooks/ in the browser (PORT=...)
	$(MARIMO) edit notebooks --host 127.0.0.1 $(PORT_FLAG)

edit: ## Edit a notebook (NOTEBOOK=..., PORT=...)
	$(MARIMO) edit $(NOTEBOOK) --host 127.0.0.1 $(PORT_FLAG)

run: ## Serve an app headless (APP=..., PORT=...)
	$(MARIMO) run $(APP) --headless --host 127.0.0.1 $(PORT_FLAG)

new: ## Create notebooks/NAME.py (NAME=...)
	@test -n "$(NAME)" || { echo "usage: make new NAME=<name>"; exit 2; }
	@test ! -e "notebooks/$(NAME).py" || { echo "notebooks/$(NAME).py already exists"; exit 1; }
	@mkdir -p "$(dir notebooks/$(NAME).py)"
	@printf '%s\n' '"""Notebook: $(NAME)."""' '' 'import marimo' '' '__generated_with = "0.26.1"' 'app = marimo.App()' '' '' '@app.cell' 'def _():' '    import marimo as mo' '' '    return (mo,)' '' '' 'if __name__ == "__main__":' '    app.run()' > "notebooks/$(NAME).py"
	@echo "created notebooks/$(NAME).py"

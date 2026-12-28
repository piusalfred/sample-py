COOKIECUTTER := uvx cookiecutter

.DEFAULT_GOAL := test
.PHONY: test

# Generates two projects and runs their checks; long names catch wrapping bugs.
test:
	@set -e; out=$$(mktemp -d); trap 'rm -rf "$$out"' EXIT; \
	for name in my-project a-considerably-longer-project-name-for-wrapping; do \
		$(COOKIECUTTER) . --no-input --output-dir "$$out" project_name=$$name; \
		$(MAKE) -C "$$out/$$name" check test main ARGS=--check; \
	done

.DEFAULT_GOAL := help

UV ?= uv
UV_PYTHON ?=
# For example DJANGO=5.2 runs the tests on the latest Django 5.2.
DJANGO ?=
PYTHON ?= python3
PACKAGE ?= calaccess_raw
COVERAGE_FAIL_UNDER ?= 80
TEST_ARGS ?=
# uv stops with "No environment file found" when UV_ENV_FILE names a file that
# does not exist (common in a fresh worktree). Skip dotenv loading only when the
# file uv would read is missing; a file that exists is always used.
ENV_FILE := $(or $(UV_ENV_FILE),.env)
# Escape spaces so wildcard treats a path with spaces as one filename.
EMPTY :=
SPACE := $(EMPTY) $(EMPTY)
ENV_FILE_ESCAPED := $(subst $(SPACE),\$(SPACE),$(ENV_FILE))
RUN = $(if $(UV_PYTHON),UV_PYTHON=$(UV_PYTHON)) $(UV) run $(if $(wildcard $(ENV_FILE_ESCAPED)),,--no-env-file)

.PHONY: bootstrap docs testload testdocs testutils testannotations testfields testcommands testadmins testmodels test-tooling setup load rs runserver shell sh ship all help bootstrap prune-worktrees run install install-all install-dev install-test install-test-extras check verify diff-check lint format-check format fix type-check dependency-check workflow-check manifest-check test test-serial test-parallel coverage build package-check package-verify hooks clean suppression-check link-skills

help: ## Show available commands
	@awk 'BEGIN {FS = ":.*## "}; /^[a-zA-Z0-9_-]+:.*## / {printf "%-18s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

setup: ## Prepare this checkout and install locked dependencies
	$(PYTHON) scripts/worktree_bootstrap.py --uv "$(UV)"
	$(MAKE) link-skills

link-skills: ## Link .claude/skills to .github/skills so Claude Code finds the project skills
	@if [ -e .claude/skills ] && [ ! -L .claude/skills ]; then \
		echo ".claude/skills is a real folder, not a link. Move it aside first (keep any skills you wrote there), then run make link-skills again." >&2; \
		exit 1; \
	fi
	mkdir -p .claude
	ln -sfn ../.github/skills .claude/skills

prune-worktrees: ## List finished worktrees that are safe to remove (ARGS=--apply removes them)
	$(PYTHON) scripts/worktree_prune.py $(ARGS)

run: ## Run any command in the project environment, for example: make run ARGS="pytest -x"
	$(RUN) $(ARGS)

install: install-all ## Install all development dependencies

install-all: ## Install every optional dependency group
	$(UV) sync --all-groups --locked

install-dev: ## Install dependencies for static checks
	$(UV) sync --group dev --locked

install-test: ## Install dependencies for tests
	$(UV) sync --group test --locked $(if $(UV_PYTHON),--python $(UV_PYTHON))

install-test-extras: ## Install optional test utilities
	$(UV) sync --group test --group test-extras --locked $(if $(UV_PYTHON),--python $(UV_PYTHON))

all: verify ## Run the complete verification suite

check: diff-check lint format-check type-check dependency-check workflow-check suppression-check ## Run fast, non-mutating code checks

verify: check test test-tooling manifest-check build ## Run all local CI checks

diff-check: ## Check the diff for whitespace errors
	git diff --check

lint: ## Check code with Ruff
	$(RUN) ruff check

format-check: ## Check formatting with Ruff
	$(RUN) ruff format --check

format: ## Format code with Ruff
	$(RUN) ruff format

fix: ## Apply Ruff lint fixes and formatting
	$(RUN) ruff check --fix
	$(RUN) ruff format

type-check: ## Check static types with ty
	$(RUN) ty check

dependency-check: ## Check dependency declarations with Deptry
	$(RUN) deptry .

workflow-check: ## Audit GitHub Actions workflows with Zizmor
	$(RUN) zizmor .github/workflows

suppression-check: ## Fail if lint or type-check suppressions grew past the baseline
	$(RUN) python scripts/check_suppression_inventory.py

manifest-check: ## Check source distribution contents
	$(RUN) check-manifest

test: ## Run tests serially (DJANGO=5.2 to pick a Django series)
	$(RUN) $(if $(DJANGO),--with "django==$(DJANGO).*") pytest $(TEST_ARGS)

test-tooling: ## Run the tests for the development scripts (needs Python 3.11 or newer; 3.12 is the project default)
	$(RUN) pytest tests/tooling scripts --doctest-modules -o addopts="" -o norecursedirs=""

test-serial: test ## Run tests without parallel workers

test-parallel: ## Run independent tests with parallel workers
	$(RUN) pytest -n auto $(TEST_ARGS)

coverage: ## Enforce coverage for PACKAGE
	@test -n "$(PACKAGE)" || { echo "Set PACKAGE to the library import name."; exit 2; }
	$(RUN) pytest $(TEST_ARGS) --cov="$(PACKAGE)" --cov-branch --cov-report=term-missing:skip-covered --cov-fail-under="$(COVERAGE_FAIL_UNDER)"

build: ## Build source and wheel distributions
	rm -rf dist
	$(UV) build --sdist --wheel
	$(RUN) twine check dist/*

package-check: ## Build, install, and import PACKAGE in an isolated environment
	@test -n "$(PACKAGE)" || { echo "Set PACKAGE to the library import name."; exit 2; }
	@temp_dir=$$(mktemp -d); trap 'rm -rf "$$temp_dir"' EXIT; \
	$(UV) build --wheel --out-dir "$$temp_dir/dist"; \
	$(RUN) check-wheel-contents "$$temp_dir"/dist/*.whl; \
	$(UV) venv --no-project "$$temp_dir/venv"; \
	$(UV) pip install --python "$$temp_dir/venv/bin/python" "$$temp_dir"/dist/*.whl; \
	cd "$$temp_dir" && "$$temp_dir/venv/bin/python" -c 'import importlib; importlib.import_module("$(PACKAGE)")'

package-verify: package-check coverage ## Run package import and coverage checks

hooks: ## Run all pre-commit hooks (may modify files)
	$(RUN) pre-commit run --all-files

clean: ## Remove generated files and caches
	rm -rf build dist .coverage htmlcov .pytest_cache .ruff_cache .ty
	find . -maxdepth 1 -type d -name "*.egg-info" -prune -exec rm -rf {} +
	find . -path ./.venv -prune -o -type d -name __pycache__ -prune -exec rm -rf {} +

rs: runserver ## Run the example project (needs PostgreSQL and the example dependency group)

runserver: ## Run the example project's development server
	$(RUN) --group example python example/manage.py runserver

sh: shell ## Open a Django shell in the example project

shell: ## Open a Django shell in the example project
	$(RUN) --group example python example/manage.py shell

ship: build ## Upload the built release to PyPI (needs PyPI credentials; humans only)
	$(RUN) twine upload dist/* --skip-existing

bootstrap: ## Set up and start the example project (needs PostgreSQL and the example dependency group)
	$(RUN) --group example python example/manage.py makemigrations calaccess_raw
	$(RUN) --group example python example/manage.py migrate
	$(RUN) --group example python example/manage.py update
	$(RUN) --group example python example/manage.py collectstatic --noinput
	$(RUN) --group example python example/manage.py runserver

load: ## Load already-downloaded CAL-ACCESS files into the example project's database
	$(RUN) --group example python example/manage.py updatecalaccessrawdata --skip-download --skip-clean --keep-files

docs: ## Old target, kept as it was: it calls a command the app no longer has, so it fails
	$(RUN) --group example python example/manage.py createcalaccessrawmodeldocs
	cd docs && make livehtml

testload: ## Rebuild the local calaccess_raw database, then run the tests
	dropdb calaccess_raw
	createdb calaccess_raw
	$(RUN) --group example python example/manage.py migrate
	$(RUN) pytest $(TEST_ARGS)

testdocs: ## Run only the documentation tests
	$(RUN) pytest tests/test_docs.py $(TEST_ARGS)

testutils: ## Run only the utility tests
	$(RUN) pytest tests/test_utilities.py $(TEST_ARGS)

testannotations: ## Run only the annotation tests
	$(RUN) pytest tests/test_annotations.py $(TEST_ARGS)

testfields: ## Run only the field tests
	$(RUN) pytest tests/test_fields.py $(TEST_ARGS)

testcommands: ## Run only the management command tests
	$(RUN) pytest tests/test_commands.py $(TEST_ARGS)

testadmins: ## Run only the admin tests
	$(RUN) pytest tests/test_admins.py $(TEST_ARGS)

testmodels: ## Run only the model tests
	$(RUN) pytest tests/test_models.py $(TEST_ARGS)

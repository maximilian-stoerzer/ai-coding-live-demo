# Makefile — stack-agnostic quality-gate targets.
#
# The TARGET NAMES are universal and referenced by CI (.github/workflows/*).
# The COMMANDS below are the STACK PROFILE (default: Python). PROJEKT_CUSTOMIZING.md
# swaps the commands for your stack (Node, Go, Java, ...) — but keeps the target names,
# so the CI pipeline never changes. Thresholds are overridable via env (?=).

PKG            ?= src
COV_MIN        ?= 80
COV_BRANCH_MIN ?= 70

# Python profile: environment managed with uv (never `python -m venv` / system pip).
# All tool calls below resolve to the project environment .venv/.
# VENV is overridable (e.g. `make all VENV=$$HOME/venv-buch`) for checkouts on filesystems
# that cannot hold a virtual environment (network or Windows mounts).
VENV ?= $(CURDIR)/.venv
export VIRTUAL_ENV := $(VENV)
# Windows keeps the tools in Scripts/ and separates PATH entries with a semicolon.
ifeq ($(OS),Windows_NT)
export PATH        := $(VENV)/Scripts;$(PATH)
else
export PATH        := $(VENV)/bin:$(PATH)
endif

.PHONY: setup lint format typecheck test coverage mutation property sast secrets sbom conformance all help

setup: ## install toolchain + dev dependencies (Python profile: uv)
	@command -v uv >/dev/null 2>&1 || { echo "uv missing: https://docs.astral.sh/uv/ (macOS: curl -LsSf https://astral.sh/uv/install.sh | sh)"; exit 1; }
	uv venv --allow-existing $(VENV)
	uv pip sync requirements-dev.lock
	uv pip install --no-deps -e .

lint: ## linter
	ruff check $(PKG)

format: ## format check (no write)
	ruff format --check $(PKG)

typecheck: ## static type check
	mypy $(PKG)

test: ## unit tests + coverage gate (PR scope)
	pytest -m "not nightly" --cov=$(PKG) --cov-branch --cov-fail-under=$(COV_MIN) --cov-report=json:coverage.json --cov-report=term
	python scripts/pruefe_zweigabdeckung.py coverage.json $(COV_BRANCH_MIN)

coverage: ## full coverage incl. integration (nightly)
	pytest --cov=$(PKG) --cov-branch --cov-report=xml

mutation: ## mutation testing (nightly)
	mutmut run

property: ## property-based tests (hypothesis)
	pytest -m property

sast: ## static security analysis
	bandit -ll -r $(PKG)

secrets: ## local secret scan
	gitleaks detect --no-banner

sbom: ## generate CycloneDX SBOM
	cyclonedx-py environment -o sbom.cdx.json

conformance: ## architecture / layer conformance
	lint-imports

all: lint format typecheck test conformance sast ## full local gate run (pre-push)

help: ## list targets
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN{FS=":.*?## "}{printf "  \033[36m%-12s\033[0m %s\n",$$1,$$2}'

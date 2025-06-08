.DEFAULT_GOAL := all
.PHONY: build-dev python-lint rust-lint lint ty clean test

sources = python/sonrw tests

export LIBTORCH_USE_PYTORCH := ${LIBTORCH_USE_PYTORCH}

build-dev:
	uv sync --dev --group lint
	uv pip install -e . --verbose --force-reinstall

format:
	uv run ruff check --fix $(sources)
	uv run ruff format $(sources)
	cargo fmt

python-lint:
	uv run ruff check .
	uv run ruff format --check .

rust-lint:
	source .venv/bin/activate
	cargo fmt --check
	cargo clippy -- -D warnings

lint: python-lint rust-lint

ty:
	uv run ty check

test:
	uv run pytest

all: format build-dev lint test

clean:
	rm -rf `find . -name __pycache__`
	rm -f `find . -type f -name '*.py[co]' `
	rm -f `find . -type f -name '*~' `
	rm -f `find . -type f -name '.*~' `
	rm -rf src/self_schema.py
	rm -rf .cache
	rm -rf htmlcov
	rm -rf .pytest_cache
	rm -rf *.egg-info
	rm -f .coverage
	rm -f .coverage.*
	rm -rf build
	rm -rf perf.data*
	rm -rf python/sonrw/*.so

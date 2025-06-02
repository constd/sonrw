.PHONY: build-dev lint pyright

export LIBTORCH_USE_PYTORCH := ${LIBTORCH_USE_PYTORCH}

build-dev:
	uv sync --dev --group lint
	uv pip install -e . --verbose --force-reinstall

lint:
	uv run ruff check .
	uv run ruff format --check .
	cargo fmt --check
	cargo clippy -- -D warnings

pyright:
	uv run basedpyright

install-dev:
	uv sync --dev

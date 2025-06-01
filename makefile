.PHONY: build-dev lint pyright

build-dev:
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

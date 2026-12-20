.DEFAULT_GOAL := help
.PHONY: help install format lint docstring test docs check build
help:
	@echo "make install | format | lint | docstring | test | docs | check | build"
install:
	uv sync --locked --all-groups
format:
	uv run --locked ruff check --fix .
	uv run --locked ruff format .
lint:
	uv run --locked ruff check .
	uv run --locked ruff format --check .
	uv run --locked mypy src
docstring:
	uv run --locked ruff check --select D src
test:
	uv run --locked pytest --doctest-modules src tests --cov=insert_project_name_here --cov-report=term-missing
docs:
	uv run --locked --group docs sphinx-build -W -b doctest docs docs/_build/doctest
	uv run --locked --group docs sphinx-build -W -b html docs docs/_build/html
check: lint docstring test docs
	uv run --locked python examples/quickstart.py
build:
	uv build

# Template setup
.PHONY: preview init
export NAME
preview:
	@python scripts/init_project.py --dry-run -- "$$NAME"
init:
	@python scripts/init_project.py -- "$$NAME"

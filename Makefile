.PHONY: install test lint format verify run all

install:
	pip install -e ".[dev]"

test:
	pytest --cov=src --cov-report=term-missing

lint:
	ruff check src tests
	ruff format --check src tests

format:
	ruff check --fix src tests
	ruff format src tests

verify:
	lint-imports

run:
	python -m src.main

# Full validation (what CI would run)
all: lint verify test
	@echo "All checks passed"

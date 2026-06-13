.PHONY: install test lint

install:
	python -m pip install -e ".[dev]"

test:
	python -m pytest

lint:
	python -m pyflakes src tests || true

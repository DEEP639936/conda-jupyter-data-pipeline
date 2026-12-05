.PHONY: install test lint format notebook

install:
	python -m pip install -e .

test:
	pytest -q

lint:
	ruff check .

format:
	ruff format .

notebook:
	jupyter lab

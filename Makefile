.PHONY: type-check test test-unit format install cleanup

type-check:
	poetry run mypy src
	poetry run mypy tests

test:
	poetry run pytest -s --junit-xml=tests-results.xml

test-unit:
	poetry run pytest --disable-warnings -s -m "not integration" --junit-xml=tests-results.xml

format:
	poetry run black src tests
	poetry run isort src tests

install:
	poetry install
	# ideally, also run `poetry run pre-commit install` here

cleanup:
	rm -rf src/**/__pycache__
	rm -rf tests/**/__pycache__
	rm -rf .mypy_cache
	rm -rf .pytest_cache
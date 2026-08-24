.PHONY: lint format fix typecheck security complexity test check

lint:
	poetry run ruff check src

format:
	poetry run ruff format src

fix:
	poetry run ruff check src --fix
	poetry run ruff format src

typecheck:
	poetry run mypy src

security:
	poetry run bandit -r src -lll -x .venv,venv,tests,migrations

complexity:
	poetry run radon cc src -a
	poetry run radon mi src -s

test:
	poetry run pytest

check: lint typecheck security complexity
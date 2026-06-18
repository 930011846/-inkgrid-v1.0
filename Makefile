.PHONY: install dev test lint clean gen-types

install:
	uv sync
	npm install

dev:
	@echo "Starting API server..."
	uv run uvicorn inkgrid_api.main:app --reload --port 8000 &
	@echo "Starting Celery worker..."
	uv run celery -A inkgrid_api.tasks.celery_app worker -l info &
	@echo "Starting Frontend dev server..."
	npm run dev

test:
	uv run pytest -v
	npm test

lint:
	uv run ruff check packages/
	npm run lint

gen-types:
	curl -s http://localhost:8000/openapi.json > packages/shared-types/openapi.yaml
	npx openapi-typescript packages/shared-types/openapi.yaml -o packages/frontend/src/types/api.ts

clean:
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	rm -rf packages/frontend/dist packages/*/dist packages/*/build .venv

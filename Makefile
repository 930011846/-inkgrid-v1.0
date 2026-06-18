.PHONY: install dev test lint gen-types clean

install:
	uv sync
	cd packages/frontend && npm install

dev:
	@echo "Starting API..."
	cd packages/backend && uv run uvicorn inkgrid_api.main:app --reload --port 8000 &
	@echo "Starting Frontend..."
	cd packages/frontend && npm run dev &
	@echo "API: http://localhost:8000  Docs: http://localhost:8000/docs  Frontend: http://localhost:5173"

test:
	uv run pytest packages/shared-py/tests packages/engine/tests packages/backend/tests -v
	cd packages/frontend && npx vitest run

lint:
	uv run ruff check packages/
	cd packages/frontend && npx eslint src/

gen-types:
	curl -s http://localhost:8000/openapi.json > packages/shared-types/openapi.yaml
	cd packages/frontend && npx openapi-typescript ../shared-types/openapi.yaml -o src/types/api.ts

clean:
	Get-ChildItem -Recurse -Directory -Filter __pycache__ | Remove-Item -Recurse -Force -ErrorAction SilentlyContinue
	Get-ChildItem -Recurse -Directory -Filter .pytest_cache | Remove-Item -Recurse -Force -ErrorAction SilentlyContinue

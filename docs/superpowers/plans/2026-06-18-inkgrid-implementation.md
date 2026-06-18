# 墨格 InkGrid — 完整重构实施计划

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (- [ ]) syntax for tracking.

**Goal:** 从零重建墨格 InkGrid 项目框架——模块化 Monorepo（shared-py + engine + backend + frontend），含完整 UI 设计文件

**Architecture:** uv workspaces 管理 Python 包，Vite 管理前端。shared-py 放领域模型，engine 放纯排版逻辑，backend 做 API 层，frontend 做 React SPA。类型从 FastAPI OpenAPI 自动生成到前端。

**Tech Stack:** Python 3.12+, FastAPI, Celery, Redis, python-docx, Pydantic, React 18, TypeScript, TailwindCSS, Vite, Phosphor Icons, uv, Ruff, ESLint, Vitest, pytest---

## Phase 1: 项目骨架与工作区配置

### Task 1.1: 根目录工作区配置

**Files:**
- Create: D:\AI\vs code\墨格inkgrid\pyproject.toml
- Create: D:\AI\vs code\墨格inkgrid\Makefile
- Create: D:\AI\vs code\墨格inkgrid\.editorconfig
- Create: D:\AI\vs code\墨格inkgrid\ruff.toml
- Create: D:\AI\vs code\墨格inkgrid\.gitignore

- [ ] **Step 1: 创建根 pyproject.toml**

`	oml
[project]
name = "inkgrid"
version = "2.0.0"
description = "墨格 InkGrid - 论文格式自动排版"
requires-python = ">=3.12"

[tool.uv.workspace]
members = ["packages/shared-py", "packages/engine", "packages/backend"]

[tool.uv]
dev-dependencies = [
    "pytest>=8.0",
    "pytest-cov>=5.0",
    "ruff>=0.5",
]
`

- [ ] **Step 2: 创建 Makefile**

`makefile
.PHONY: install dev test lint gen-types clean

install:
	uv sync
	cd packages/frontend && npm install

dev:
	@echo "Starting Redis..."
	redis-server --daemonize yes 2>/dev/null || echo "Redis running"
	@echo "Starting API..."
	cd packages/backend && uv run uvicorn inkgrid_api.main:app --reload --port 8000 &
	@echo "Starting Frontend..."
	cd packages/frontend && npm run dev &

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
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null
	find . -type d -name .pytest_cache -exec rm -rf {} + 2>/dev/null
`

- [ ] **Step 3: 创建 .editorconfig**

`ini
root = true
[*]
indent_style = space
indent_size = 4
end_of_line = lf
charset = utf-8
trim_trailing_whitespace = true
insert_final_newline = true

[*.{ts,tsx,js,jsx,json,css,html,yml,yaml}]
indent_size = 2
`

- [ ] **Step 4: 创建 ruff.toml**

`	oml
target-version = "py312"
line-length = 100

[lint]
select = ["E", "F", "I", "N", "W", "UP", "B", "SIM"]
ignore = ["E501"]

[format]
quote-style = "double"
indent-style = "space"
`

- [ ] **Step 5: 创建 .gitignore**

`gitignore
__pycache__/
*.pyc
.venv/
node_modules/
dist/
.env
uploads/
*.log
.pytest_cache/
.coverage
htmlcov/
.superpowers/
`

- [ ] **Step 6: 初始化 git 并提交**

`ash
cd "D:\AI\vs code\墨格inkgrid"
git init
git add -A
git commit -m "chore: init project skeleton with workspace config"
`

---

### Task 1.2: 部署配置

**Files:**
- Create: D:\AI\vs code\墨格inkgrid\deploy\docker-compose.yml
- Create: D:\AI\vs code\墨格inkgrid\deploy\Dockerfile.api
- Create: D:\AI\vs code\墨格inkgrid\deploy\Dockerfile.worker

- [ ] **Step 1: 创建 docker-compose.yml**

`yaml
version: "3.8"
services:
  redis:
    image: redis:7-alpine
    ports: ["6379:6379"]

  api:
    build:
      context: ..
      dockerfile: deploy/Dockerfile.api
    ports: ["8000:8000"]
    environment:
      REDIS_URL: redis://redis:6379/0
      UPLOAD_DIR: /data/uploads
    volumes:
      - uploads:/data/uploads
    depends_on: [redis]

  worker:
    build:
      context: ..
      dockerfile: deploy/Dockerfile.worker
    environment:
      REDIS_URL: redis://redis:6379/0
      UPLOAD_DIR: /data/uploads
    volumes:
      - uploads:/data/uploads
    depends_on: [redis]

volumes:
  uploads:
`

- [ ] **Step 2: 创建 Dockerfile.api**

`dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY pyproject.toml .
COPY packages/shared-py packages/shared-py
COPY packages/engine packages/engine
COPY packages/backend packages/backend
RUN pip install uv && uv sync --no-dev
CMD ["uv", "run", "uvicorn", "inkgrid_api.main:app", "--host", "0.0.0.0", "--port", "8000"]
`

- [ ] **Step 3: 创建 Dockerfile.worker**

`dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY pyproject.toml .
COPY packages/shared-py packages/shared-py
COPY packages/engine packages/engine
COPY packages/backend packages/backend
RUN pip install uv && uv sync --no-dev
CMD ["uv", "run", "celery", "-A", "inkgrid_api.core.celery_app", "worker", "--loglevel=info"]
`

- [ ] **Step 4: 提交**

`ash
git add deploy/
git commit -m "chore: add docker deployment config"
`

---

## Phase 2: shared-py 公共包

### Task 2.1: shared-py 包骨架

**Files:**
- Create: packages/shared-py/pyproject.toml
- Create: packages/shared-py/src/inkgrid_shared/__init__.py
- Create: packages/shared-py/src/inkgrid_shared/py.typed
- Create: packages/shared-py/tests/__init__.py

- [ ] **Step 1: 创建 pyproject.toml**

`	oml
[project]
name = "inkgrid-shared"
version = "2.0.0"
description = "墨格 InkGrid 共享领域模型"
requires-python = ">=3.12"
dependencies = ["pydantic>=2.0"]

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.hatch.build.targets.wheel]
packages = ["src/inkgrid_shared"]
`

### Task 2.2: shared-py 枚举定义

**Files:**
- Create: packages/shared-py/src/inkgrid_shared/enums.py
- Create: packages/shared-py/tests/test_enums.py

实现 FontSize, Alignment, SectionType, CheckStatus, TaskStatus, SchoolKey 六个枚举，含 from_pt/to_pt 工具方法。

### Task 2.3: shared-py Pydantic 数据模型

**Files:**
- Create: packages/shared-py/src/inkgrid_shared/models.py
- Create: packages/shared-py/tests/test_models.py

实现 FontSpec, ParagraphSpec, SectionRule, FormatRules, PaperSection, Paper, DiffItem, DiffResult, CheckItem, CheckResult。

### Task 2.4: shared-py 工具函数

**Files:**
- Create: packages/shared-py/src/inkgrid_shared/utils.py
- Create: packages/shared-py/tests/test_utils.py

实现 pt_to_cm, cm_to_pt, inches_to_cm, parse_line_spacing。

---

## Phase 3: engine 排版引擎

### Task 3.1: engine 骨架 + YAML 规则库

资源文件 
esources/rules/gb7713.yaml 和 
esources/rules/zunyi.yaml，涵盖 paper_title 到 reference 的全部 section type。

### Task 3.2: rules_loader.py

从 YAML 加载并解析为 FormatRules 对象，支持 list_available_rules 和 get_rules_for_school。

### Task 3.3: parser.py

解析 docx 文件，提取段落文本、样式、字体信息，分类 section_type，返回 Paper 对象。

### Task 3.4: formatter.py

根据 FormatRules 将格式应用到 docx 段落 (字体、对齐、缩进、行距)，输出新 docx 文件。

### Task 3.5: diff.py + checker.py

对比排版前后差异 (DiffResult)，合规检查 (结构完整性、关键词、参考文献等)。

---

## Phase 4: backend FastAPI 服务

### Task 4.1: backend 骨架

FastAPI app + Celery 配置 + 依赖注入 + Pydantic Settings。

### Task 4.2: API 端点 + schemas

`
GET    /api/v1/standards          -> 标准列表
POST   /api/v1/upload             -> 上传文件
GET    /api/v1/tasks/{id}         -> 任务状态
GET    /api/v1/tasks/{id}/diff    -> 差异对比
GET    /api/v1/export/{id}        -> 文件下载
`

---

## Phase 5: frontend React SPA

### Task 5.1: Vite + React + Tailwind 初始化

### Task 5.2: 应用路由 + API client + 基础组件

4 页路由：/select, /upload, /formatting/:taskId, /result/:taskId  
共享组件: Button, Card, StepIndicator, ProgressBar, Layout

### Task 5.3-5.6: 四个页面实现

- SelectStandardPage: 标准选择卡片列表
- UploadFilePage: 拖拽上传 + 文件信息
- FormattingPage: 进度阶段 + 墨点动画
- PreviewExportPage: 差异面板 + 合规摘要 + 导出

---

## Phase 6: UI 设计文件

### Task 6.1: 设计文档落地到 界面UI设计/

- design-tokens.md — 颜色/字体/间距/圆角全部 token
- screens-flow.md — 4 步流程图 + 页面线框图
- components-spec.md — 组件规范与代码示例

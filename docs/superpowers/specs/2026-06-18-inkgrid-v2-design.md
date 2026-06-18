# 墨格 InkGrid — 重构设计方案

> 日期：2026-06-18 | 状态：设计中 | 版本：2.0

## 1. 背景与目标

墨格 InkGrid 是一款论文格式自动排版工具，帮助中国高校学生一键将论文排版为学校或国标要求的格式。

当前 v1 版本存在以下问题：
- app.py 单体 45KB，逻辑纠缠
- rule_engine.py 和 analyzer.py 重复定义格式规则
- 零测试，改不动
- Flask 模板渲染，UX 陈旧
- 新增学校标准需改多处代码，不可扩展
- 前后端类型手动同步，易出错

**本次重构目标：** 建立模块化、可测试、可扩展的工程框架，修复所有架构问题。

## 2. 技术决策

| 决策 | 选择 | 理由 |
|------|------|------|
| 平台 | Web 优先 | 桌面端体验好，开发迭代快，API 后续服务移动端 |
| 前端 | React 18 + TypeScript + Vite + TailwindCSS | 生态最大，与后续 React Native 共享逻辑 |
| 后端 | FastAPI (Python 3.12+) | 异步支持好，原生 OpenAPI，排版引擎零桥接 |
| 任务处理 | Celery + Redis | 大文件不阻塞，支持进度查询和重试 |
| 架构 | 模块化 Monorepo | 清晰分层，各自独立可测，单仓库易管理 |

## 3. 项目结构

`
墨格inkgrid/
├── packages/
│   ├── shared-py/              # Python 公共包
│   │   ├── src/inkgrid_shared/
│   │   │   ├── models/         # 领域模型 (Paper, Section, FormatRule, DiffResult)
│   │   │   ├── enums/          # 枚举 (FontSize, Alignment, CheckStatus)
│   │   │   ├── utils/          # 基础工具 (字号映射、单位转换)
│   │   │   └── py.typed
│   │   ├── tests/
│   │   └── pyproject.toml
│   │
│   ├── engine/                 # Python 排版引擎
│   │   ├── src/inkengine/
│   │   │   ├── parser/         # docx → 领域模型
│   │   │   ├── formatter/      # 格式应用
│   │   │   ├── diff/           # 排版前后差异
│   │   │   └── checker/        # 合规检查
│   │   ├── resources/
│   │   │   └── rules/          # YAML 格式规则 (gb7713.yaml, zunyi.yaml...)
│   │   ├── tests/
│   │   └── pyproject.toml
│   │
│   ├── backend/                # FastAPI 服务
│   │   ├── src/inkgrid_api/
│   │   │   ├── api/v1/         # REST 路由 (薄层)
│   │   │   ├── schemas/        # API DTO (请求/响应模型)
│   │   │   ├── services/       # 业务编排
│   │   │   ├── tasks/          # Celery 异步任务
│   │   │   ├── core/           # 配置、依赖注入、中间件
│   │   │   └── main.py
│   │   ├── tests/
│   │   └── pyproject.toml
│   │
│   ├── frontend/               # React SPA
│   │   ├── src/
│   │   │   ├── api/            # 网络层 (axios + 端点定义)
│   │   │   ├── pages/          # 页面 (select-standard, upload, formatting, preview)
│   │   │   ├── components/     # 跨页面共享组件
│   │   │   ├── hooks/          # 自定义 hooks
│   │   │   ├── styles/         # Tailwind + 品牌 tokens
│   │   │   └── types/          # openapi-typescript 自动生成
│   │   ├── tests/
│   │   └── package.json
│   │
│   └── shared-types/           # OpenAPI 规范文件
│       └── openapi.yaml
│
├── deploy/
│   ├── docker-compose.yml
│   ├── Dockerfile.api
│   └── Dockerfile.worker
│
├── .github/                    # CI 配置
├── pyproject.toml              # uv workspaces 统一管理
├── .editorconfig               # 编辑器规范
├── ruff.toml                   # Python lint
├── eslint.config.mjs           # JS/TS lint
├── Makefile
└── README.md
`

## 4. 核心设计

### 4.1 依赖方向

`
shared-py (Pydantic 领域模型)     ← 零依赖
    ↑                ↑
engine              backend
    ↑
    └── backend.services 编排 engine 能力
`

- shared-py 是最底层，只定义数据结构
- engine 依赖 shared-py，不依赖任何 Web 框架
- backend 依赖 shared-py + engine

### 4.2 排版引擎数据流

`
docx文件 → Parser → Paper(领域模型) → Formatter → Paper(已排版) → docx文件
                ↑                        ↑
          resources/rules/*.yaml    checker → DiffResult
`

Parser 和 Formatter 是纯函数，输入输出均为领域模型，便于单元测试。

### 4.3 格式规则 YAML

规则从代码中抽离到 YAML 文件，新增学校 = 新增一个 YAML 文件 + 注册名称映射：

`yaml
# resources/rules/gb7713.yaml
school: "国标默认"
source: "GB/T 7713.1-2006"
paper_title:
  chinese_font: { name: "黑体", size: "二号", bold: true }
  paragraph: { alignment: "居中", first_line_indent: "0字符" }
body_text:
  chinese_font: { name: "宋体", size: "小四" }
  paragraph: { first_line_indent: "2字符", line_spacing: "1.5倍" }
`

### 4.4 后端分层

`
api/v1/     → 薄层：参数校验 + 调用 service (不做业务逻辑)
schemas/    → API 专用 DTO (与领域模型隔离)
services/   → 业务编排：调 engine 完成排版全流程
tasks/      → Celery 异步任务包装
core/       → 配置、依赖注入、中间件
`

### 4.5 类型同步机制

`
FastAPI (Pydantic schemas)
    → GET /openapi.json (自动导出)
    → packages/shared-types/openapi.yaml
    → openapi-typescript 生成
    → packages/frontend/src/types/api.ts
`

改 API 即自动更新前端类型，零手动同步。

### 4.6 前端组件就近原则

`
pages/select-standard/
  SelectStandardPage.tsx   ← 页面主体
  StandardCard.tsx         ← 就近组件 (仅该页使用)
  useStandards.ts          ← 就近 hook
components/               ← 仅跨页面共享组件
  Button.tsx, Card.tsx, ProgressBar.tsx
`

### 4.7 工作区统一管理

`makefile
make install    → uv sync + npm install
make dev        → API + Worker + Frontend + Redis
make test       → pytest + vitest
make lint       → ruff check + eslint
make gen-types  → 导出 OpenAPI → 生成前端类型
make build      → 前端构建生产包
`

## 5. 品牌设计保留

沿用 v1 的 DESIGN.md 品牌系统：
- 色彩：纸白 #F5F0E8 / 墨色 #2C2416 / 朱红 #C83C23
- 字体：系统字体栈 (PingFang SC, Microsoft YaHei, Noto Sans CJK SC)
- 间距：8dp 基准
- 4 步流程：选标准 → 上传 → 排版 → 导出

## 6. 不做的事 (v2.0 范围外)

- 不做移动端 (React Native)
- 不做用户系统 / 登录
- 不做历史记录持久化
- 不做 PDF 导出（后续增量添加）
- DeepSeek AI 增强保持可选，不作为核心功能

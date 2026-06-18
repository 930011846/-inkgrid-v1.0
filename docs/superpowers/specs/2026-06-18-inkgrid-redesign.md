# 墨格 InkGrid — 完整重构设计文档

> 日期: 2026-06-18 | 版本: 2.0 | 状态: 已确认

## 一、产品概述

**墨格 InkGrid** 是一款 Web 应用，帮助中国高校学生一键将论文排版为学校或国标要求的格式。核心理念：纸墨之间的格式秩序——让 InkGrid 代替手调。

### 目标用户

| 角色 | 场景 | 痛点 |
|------|------|------|
| 本科毕业生 | 毕业论文排版 | 手调格式 2-4 小时，反复被打回 |
| 研究生 | 课程论文/学术投稿 | 多人合写格式不统一 |
| 指导教师 | 审阅学生论文 | 收到格式混乱的 docx |

### 核心流程

```
选标准 → 上传文件 → 排版处理 → 预览导出
(4 步，每屏一个任务)
```

## 二、技术架构

### 平台策略
- **Web 优先**：React SPA + FastAPI REST API
- API 设计为后续 React Native 移动端预留接口

### 架构：模块化 Monorepo

```
packages/shared-py/     → Python 公共包 (Pydantic 领域模型、枚举、工具)
packages/engine/        → 排版引擎 (纯逻辑，规则 YAML 外置)
packages/backend/       → FastAPI 服务层 (API 模型 ↔ 领域模型隔离)
packages/frontend/      → React SPA (网络层 + 就近原则)
packages/shared-types/  → OpenAPI 单源 → TypeScript 类型自动生成
```

### 技术栈

| 层 | 技术 | 说明 |
|----|------|------|
| 排版引擎 | Python + python-docx | Word 文档解析与格式应用 |
| 后端 | FastAPI + Celery + Redis | 异步任务队列处理排版 |
| 前端 | React 18 + TypeScript + TailwindCSS | SPA，品牌设计系统 |
| 图标 | Phosphor Icons (Bold) | 统一描边宽度 |
| 类型同步 | FastAPI → openapi.json → openapi-typescript | 单源生成，零手动同步 |
| Python 包管理 | uv workspaces | 统一多包依赖管理 |
| 代码规范 | Ruff (Python) + ESLint (TS) | 统一 lint |

## 三、包详细设计

### 3.1 shared-py — Python 公共包

**职责**：所有 Python 包共享的领域模型、枚举、基础工具。不依赖 FastAPI、不依赖 python-docx。

**目录结构**：
```
packages/shared-py/
├── src/inkgrid_shared/
│   ├── __init__.py
│   ├── models.py          ← Paper, Section, FormatRule, DiffResult
│   ├── enums.py            ← FontSize, Alignment, CheckStatus, TaskStatus
│   ├── utils.py            ← 字号映射、单位转换等纯函数
│   └── py.typed
├── tests/
│   ├── test_models.py
│   ├── test_enums.py
│   └── test_utils.py
└── pyproject.toml
```

**数据模型**：
```python
# models.py
from pydantic import BaseModel
from .enums import FontSize, Alignment, SectionType

class FontSpec(BaseModel):
    name: str           # "宋体" / "Times New Roman"
    size: FontSize      # 枚举: 小二/三号/小四...
    bold: bool = False
    italic: bool = False

class ParagraphSpec(BaseModel):
    alignment: Alignment = Alignment.JUSTIFY
    first_line_indent: str = "0字符"
    line_spacing: str = "1.5倍"
    space_before: str = "0行"
    space_after: str = "0行"

class SectionRule(BaseModel):
    section_type: SectionType
    chinese_font: FontSpec
    western_font: FontSpec
    paragraph: ParagraphSpec

class FormatRules(BaseModel):
    school: str
    source: str
    rules: dict[SectionType, SectionRule]
```

### 3.2 engine — 排版引擎

**职责**：纯排版逻辑——解析 docx → 分析结构 → 应用格式 → 生成结果。依赖 shared-py，不依赖 FastAPI。

**目录结构**：
```
packages/engine/
├── src/inkengine/
│   ├── __init__.py
│   ├── parser.py          ← docx → Paper 领域模型
│   ├── formatter.py       ← 领域模型 + Rules → 已排版 docx
│   ├── diff.py            ← 排版前后格式差异对比
│   └── checker.py         ← 合规检查 (结构完整性等)
├── resources/
│   └── rules/
│       ├── gb7713.yaml     ← 国标默认规则
│       └── zunyi.yaml      ← 遵义医科大学规则
├── tests/
│   ├── test_parser.py
│   ├── test_formatter.py
│   ├── test_diff.py
│   ├── test_checker.py
│   └── fixtures/           ← 测试用 docx 文件
└── pyproject.toml
```

**YAML 规则格式**：
```yaml
school: "国标默认"
source: "GB/T 7713.1-2006"
sections:
  paper_title:
    chinese_font: { name: "黑体", size: "二号", bold: true }
    western_font: { name: "Times New Roman", size: "二号", bold: true }
    paragraph: { alignment: "居中", first_line_indent: "0字符" }
  abstract_heading:
    chinese_font: { name: "黑体", size: "小四", bold: true }
    paragraph: { alignment: "两端对齐" }
  body_text:
    chinese_font: { name: "宋体", size: "小四" }
    paragraph: { first_line_indent: "2字符", line_spacing: "1.5倍" }
```

### 3.3 backend — FastAPI 服务层

**职责**：HTTP API、任务调度、文件管理。API 模型（DTO）与领域模型严格隔离。

**目录结构**：
```
packages/backend/
├── src/inkgrid_api/
│   ├── __init__.py
│   ├── main.py             ← FastAPI app 入口
│   ├── api/
│   │   └── v1/
│   │       ├── __init__.py
│   │       ├── standards.py ← GET /api/v1/standards
│   │       ├── upload.py    ← POST /api/v1/upload
│   │       ├── tasks.py     ← GET /api/v1/tasks/{id}
│   │       └── export.py    ← GET /api/v1/export/{id}
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── standards.py    ← StandardResponse DTO
│   │   ├── upload.py       ← UploadRequest / UploadResponse DTO
│   │   ├── task.py         ← TaskStatusResponse DTO
│   │   └── export.py       ← ExportRequest DTO
│   ├── services/
│   │   ├── __init__.py
│   │   ├── format_service.py  ← 编排 engine 调用
│   │   └── export_service.py
│   ├── tasks/
│   │   ├── __init__.py
│   │   └── format_task.py   ← Celery 异步排版任务
│   └── core/
│       ├── __init__.py
│       ├── config.py        ← 配置管理
│       ├── deps.py          ← 依赖注入
│       └── celery_app.py    ← Celery 配置
├── tests/
│   ├── test_api_standards.py
│   ├── test_api_upload.py
│   └── conftest.py
└── pyproject.toml
```

**API 端点设计**：
```
GET    /api/v1/standards              → 获取可用格式标准列表
POST   /api/v1/upload                 → 上传论文文件 + 选择标准
GET    /api/v1/tasks/{task_id}        → 查询排版任务状态/进度
GET    /api/v1/tasks/{task_id}/diff   → 获取排版前后差异
GET    /api/v1/export/{task_id}       → 下载排版后的文件 (docx/pdf)
```

### 3.4 frontend — React SPA

**职责**：4 步流程 UI，与后端 API 通信，展示排版结果。

**目录结构**：
```
packages/frontend/
├── src/
│   ├── main.tsx
│   ├── App.tsx              ← 路由 + 步骤状态机
│   ├── api/
│   │   ├── client.ts        ← axios 实例 + 拦截器
│   │   └── endpoints.ts     ← 类型安全的 API 调用
│   ├── pages/
│   │   ├── select-standard/ ← Step 1
│   │   │   ├── SelectStandardPage.tsx
│   │   │   ├── StandardCard.tsx
│   │   │   └── useStandards.ts
│   │   ├── upload-file/     ← Step 2
│   │   │   ├── UploadFilePage.tsx
│   │   │   ├── FileDropZone.tsx
│   │   │   ├── FileInfoCard.tsx
│   │   │   └── useUpload.ts
│   │   ├── formatting/      ← Step 3
│   │   │   ├── FormattingPage.tsx
│   │   │   ├── ProgressStages.tsx
│   │   │   ├── InkSpinner.tsx
│   │   │   └── useTaskProgress.ts
│   │   └── preview-export/   ← Step 4
│   │       ├── PreviewExportPage.tsx
│   │       ├── DiffPanel.tsx
│   │       ├── ComplianceBadge.tsx
│   │       └── useResult.ts
│   ├── components/           ← 跨页面共享
│   │   ├── Button.tsx
│   │   ├── Card.tsx
│   │   ├── StepIndicator.tsx
│   │   ├── ProgressBar.tsx
│   │   └── Layout.tsx
│   ├── hooks/
│   │   └── useStepMachine.ts  ← 4 步状态机
│   ├── styles/
│   │   └── brand.css          ← Tailwind 配置 + CSS 变量
│   └── types/
│       └── api.ts             ← openapi-typescript 自动生成
├── tests/
│   ├── pages/
│   └── components/
├── index.html
├── tailwind.config.ts
├── vite.config.ts
├── tsconfig.json
└── package.json
```

**路由设计**：
```
/                          → 重定向到 /select
/select                    → Step 1: 选择格式标准
/upload                    → Step 2: 上传文件
/formatting/:taskId        → Step 3: 排版进度
/result/:taskId            → Step 4: 预览导出
```

## 四、UI 设计系统

### 品牌融合

将 Minimalist-UI 规范与墨格品牌「东方书卷」融合：

| 元素 | 规范 |
|------|------|
| 画布底色 | `#FAF7F2` (纸白) |
| 卡片底色 | `#FFFFFF` |
| 正文色 | `#2C2416` (墨色，非纯黑) |
| 辅助文字 | `#8B7B6B` (淡墨) |
| 分割线 | `1px solid #E0D8C8` |
| 强调色 | `#C83C23` (朱红，仅按钮+进度) |
| 字体 Sans | SF Pro Display, Geist Sans, PingFang SC |
| 字体 Serif | Newsreader, Instrument Serif, Noto Serif CJK SC |
| 图标 | Phosphor Icons Bold (统一描边) |
| 圆角 | 卡片 12px, 按钮 6px, 标签 pill |
| 阴影 | 禁用！仅卡片 hover 极淡 diffuse |
| 动效 | 滚动入场 (translateY 12px, 600ms), 交错揭示 (80ms 间隔) |

### 反参考 (绝对不能出现)
- 不使用 Inter / Roboto / Open Sans
- 不使用 Lucide / Feather 图标
- 不使用 shadow-md / shadow-lg
- 不使用渐变 / 霓虹色 / 3D 玻璃效果
- 不使用 rounded-full 于大容器
- 不使用 Emoji
- 不使用 AI 文案套话

## 五、类型同步策略

```
FastAPI schemas (Pydantic)
    │  GET /openapi.json
    ▼
packages/shared-types/openapi.yaml
    │  openapi-typescript
    ▼
packages/frontend/src/types/api.ts
    │  import type { FormatResponse, Standard, ... }
    ▼
前端代码 100% 类型安全，零手动同步
```

## 六、测试策略

| 层 | 测试框架 | 范围 |
|----|---------|------|
| shared-py | pytest | 模型序列化、枚举转换、工具函数 |
| engine | pytest | 解析器、格式应用、差异对比、合规检查 |
| backend | pytest + httpx | API 端点、Celery 任务、文件上传下载 |
| frontend | Vitest + React Testing Library | 组件渲染、用户交互、hooks |

## 七、开发工作流

```bash
# 安装全部依赖
make install

# 启动开发环境 (API + Worker + Frontend + Redis)
make dev

# 运行全部测试
make test

# 代码检查
make lint

# 类型生成
make gen-types
```

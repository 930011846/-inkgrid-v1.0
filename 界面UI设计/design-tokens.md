# 墨格 InkGrid — Design Tokens

## 色彩

| Token | 值 | 用途 |
|-------|-----|------|
| `--paper` | `#FAF7F2` | 页面底色 |
| `--paper-warm` | `#F5F0E8` | 卡片 hover |
| `--paper-light` | `#FDFBF7` | 卡片表面 |
| `--ink` | `#2C2416` | 标题、正文 |
| `--ink-soft` | `#4A3F30` | 次要文字 |
| `--ink-muted` | `#8B7B6B` | 辅助文字 |
| `--cinnabar` | `#C83C23` | 主按钮、进度 |
| `--cinnabar-light` | `#FDE8E3` | 错误提示底 |
| `--border` | `#E0D8C8` | 分割线 |
| `--border-soft` | `#EBE4D4` | 弱分割线 |

## 字体

| 用途 | 字体栈 |
|------|--------|
| 正文 | SF Pro Display, Geist Sans, PingFang SC, Hiragino Sans GB |
| 标题 | Newsreader, Instrument Serif, Noto Serif CJK SC |
| 代码 | Geist Mono, SF Mono, JetBrains Mono |

## 字号

| 级别 | 字号 | 字重 | 用途 |
|------|------|------|------|
| Hero | 32px | 900 | 品牌大字 |
| H1 | 22px | 700 | 页面标题 |
| H2 | 18px | 600 | 章节标题 |
| Body | 15px | 400 | 正文 |
| Small | 13px | 400 | 辅助信息 |
| Caption | 11px | 500 | 标签 |

## 间距

| Token | 值 | 用途 |
|-------|-----|------|
| xs | 4px | 图标间距 |
| sm | 8px | 标签组内 |
| md | 16px | 卡片内边距 |
| lg | 24px | 页面水平 padding |
| xl | 32px | 标题间距 |
| 2xl | 48px | 页面顶部 |

## 圆角

| 元素 | 值 |
|------|-----|
| 卡片 | 12px |
| 按钮 | 6px |
| 标签 | 9999px (pill) |

## 阴影

禁用！仅卡片 hover: `0 2px 8px rgba(0,0,0,0.04)`

## 动效

- 滚动入场: `translateY(12px)` → `0`, 600ms cubic-bezier(0.16, 1, 0.3, 1)
- 按钮按下: `scale(0.98)`
- 进度条: 500ms ease-out
- 交错揭示: 80ms 间隔

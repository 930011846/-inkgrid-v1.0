# 墨格 InkGrid — 组件规范

## Button

- variant: primary (墨底白字) | secondary (白底黑字边框)
- 圆角 6px, 内边距 14px 28px
- hover: primary → bg-ink-soft, secondary → border-ink-soft
- active: scale(0.98)
- disabled: opacity 40%

## Card

- 白色底, 1px solid #E0D8C8
- 圆角 12px, 内边距 24px
- selectable 模式: cursor pointer, hover 极淡阴影
- selected 模式: border 变为朱红

## StepIndicator

- 圆形序号 (已过: 墨底白字, 当前: 墨底白字, 未来: 白底灰边)
- 步骤间连接线
- 标签文字

## ProgressBar

- 高度 6px, 圆角 full
- 底色 border, 填充色 ink
- 过渡 500ms ease-out

## FileDropZone

- 虚线边框, 圆角 12px
- 拖入时边框变墨色, 背景变 paper-warm
- FileDoc 图标居中

## ProgressStages

- 各阶段: done (绿勾) | active (旋转动画) | pending (空心圆)
- 文字: done 墨软色 | active 墨色加粗 | pending 淡墨

## DiffPanel

- 每行: 原值 (muted) → 新值 (ink bold)
- ArrowRight 图标分隔

## 图标库

Phosphor Icons Bold weight, 统一 20px-24px 尺寸

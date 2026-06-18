# 墨格 InkGrid — 页面流程

## 4 步主流程

```
/select → /upload → /formatting/:id → /result/:id
```

## Step 1: 选择标准 (/select)
- 页面标题 + 步骤指示器 (1/4)
- 标准卡片列表 (国标默认、遵义医科大学)
- 选中态: 朱红边框
- "下一步" 按钮 → /upload

## Step 2: 上传文件 (/upload)
- 步骤指示器 (2/4)
- 拖拽上传区 (虚线边框)
- 文件信息卡片 (选中后显示)
- "开始排版" 按钮 → /formatting/:taskId

## Step 3: 排版中 (/formatting/:taskId)
- 步骤指示器 (3/4)
- 进度阶段列表 (读取→分析→应用)
- 进度条 (0-100%)
- 自动跳转 → /result/:taskId

## Step 4: 预览导出 (/result/:taskId)
- 步骤指示器 (4/4)
- 格式变更列表 (before → after)
- 导出按钮 (DOCX / PDF)
- "重新排版" 链接

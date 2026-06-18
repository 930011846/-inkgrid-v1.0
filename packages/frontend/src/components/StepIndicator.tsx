interface Props {
  current: number;
  total?: number;
  labels?: string[];
}

export default function StepIndicator({ current, total = 4, labels = ["选标准", "上传", "排版", "导出"] }: Props) {
  return (
    <div className="flex items-center gap-2 mb-10">
      {Array.from({ length: total }, (_, i) => (
        <div key={i} className="flex items-center gap-2">
          <div className={`w-7 h-7 rounded-full flex items-center justify-center text-xs font-semibold transition-colors ${i + 1 <= current ? "bg-ink text-white" : "bg-white border border-border text-ink-muted"}`}>
            {i + 1}
          </div>
          <span className={`text-xs ${i + 1 <= current ? "text-ink font-medium" : "text-ink-muted"}`}>{labels[i]}</span>
          {i < total - 1 && <div className={`w-8 h-px ${i + 1 < current ? "bg-ink" : "bg-border"}`} />}
        </div>
      ))}
    </div>
  );
}

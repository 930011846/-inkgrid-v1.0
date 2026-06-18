const STEPS = ['选择标准', '上传文件', '自动排版', '预览导出']

export default function StepIndicator({ current }: { current: number }) {
  return (
    <div className="flex items-center justify-center gap-2 py-6">
      {STEPS.map((label, i) => (
        <div key={label} className="flex items-center gap-2">
          <div className={`w-7 h-7 rounded-full flex items-center justify-center text-xs font-semibold transition-colors ${
            i <= current ? 'bg-cinnabar text-white' : 'bg-paper-warm text-ink-muted'}`}>
            {i < current ? '\u2713' : i + 1}
          </div>
          <span className={`text-[13px] ${i <= current ? 'text-ink font-medium' : 'text-ink-muted'}`}>{label}</span>
          {i < 3 && <div className={`w-8 h-px ${i < current ? 'bg-cinnabar' : 'bg-[#E0D8C8]'}`} />}
        </div>
      ))}
    </div>
  )
}

interface DiffEntry { section_type: string; field: string; before: string; after: string }

export default function DiffPanel({ entries }: { entries: DiffEntry[] }) {
  if (!entries.length) return <p className="text-ink-muted text-[15px] py-8 text-center">未检测到格式变更</p>
  return (
    <div className="space-y-2">
      {entries.map((e, i) => (
        <div key={i} className="flex items-center gap-3 p-3 bg-paper-light rounded-btn border border-[#E0D8C8]">
          <span className="text-cinnabar font-semibold text-[13px]">{'\u26a0'}</span>
          <div className="flex-1 min-w-0">
            <p className="text-[14px] text-ink font-medium truncate">{e.section_type}</p>
            <p className="text-[13px] text-ink-muted">
              <span className="line-through">{e.before}</span> {'\u2192'} <span className="text-jade font-medium">{e.after}</span>
            </p>
          </div>
        </div>
      ))}
    </div>
  )
}

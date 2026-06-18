interface CheckItem { section: string; rule: string; status: string; message: string }

export default function ComplianceBadge({ items }: { items: CheckItem[] }) {
  const passes = items.filter(i => i.status === 'pass').length
  const warns = items.filter(i => i.status === 'warn').length
  const fails = items.filter(i => i.status === 'fail').length

  return (
    <div>
      <div className="flex gap-4 mb-4 text-[13px]">
        <span className="text-jade">{'\u2713'} {passes} 通过</span>
        {warns > 0 && <span className="text-[#D4A017]">{'\u26a0'} {warns} 建议</span>}
        {fails > 0 && <span className="text-cinnabar">{'\u2717'} {fails} 不通过</span>}
      </div>
      <div className="space-y-1.5">
        {items.map((item, i) => (
          <div key={i} className="flex items-center gap-2 text-[13px]">
            <span className={item.status === 'fail' ? 'text-cinnabar' : item.status === 'warn' ? 'text-[#D4A017]' : 'text-jade'}>
              {item.status === 'fail' ? '\u2717' : item.status === 'warn' ? '\u26a0' : '\u2713'}
            </span>
            <span className="text-ink-soft">{item.message}</span>
          </div>
        ))}
      </div>
    </div>
  )
}

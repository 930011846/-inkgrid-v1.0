import { ArrowRight } from "@phosphor-icons/react";

interface DiffItem { field: string; before: string; after: string; }
interface Props { title: string; changes: DiffItem[]; }

export default function DiffPanel({ title, changes }: Props) {
  return (
    <div className="card">
      <h3 className="font-semibold text-ink mb-3">{title}</h3>
      <div className="space-y-2">
        {changes.map((c, i) => (
          <div key={i} className="flex items-center gap-2 text-sm">
            <span className="text-ink-muted">{c.before}</span>
            <ArrowRight size={14} className="text-ink-muted shrink-0" />
            <span className="text-ink font-medium">{c.after}</span>
          </div>
        ))}
      </div>
    </div>
  );
}

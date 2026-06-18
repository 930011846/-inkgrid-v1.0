import { Check, Spinner } from "@phosphor-icons/react";

interface Stage { label: string; done: boolean; active: boolean; }
interface Props { stages: Stage[]; }

export default function ProgressStages({ stages }: Props) {
  return (
    <div className="card space-y-3">
      {stages.map((s, i) => (
        <div key={i} className="flex items-center gap-3">
          {s.done ? <Check size={20} className="text-jade" /> : s.active ? <Spinner size={20} className="text-ink animate-spin" /> : <div className="w-5 h-5 rounded-full border border-border" />}
          <span className={`text-sm ${s.done ? "text-ink-soft" : s.active ? "text-ink font-medium" : "text-ink-muted"}`}>{s.label}</span>
        </div>
      ))}
    </div>
  );
}

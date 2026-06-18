import { CheckCircle } from "@phosphor-icons/react";

interface Props {
  school: string;
  source: string;
  selected: boolean;
  onClick: () => void;
}

export default function StandardCard({ school, source, selected, onClick }: Props) {
  return (
    <div
      onClick={onClick}
      className={`card cursor-pointer transition-all duration-200 flex items-start gap-4 ${selected ? "border-cinnabar" : "border-border hover:shadow-[0_2px_8px_rgba(0,0,0,0.04)]"}`}
    >
      <div className={`mt-0.5 ${selected ? "text-cinnabar" : "text-border"}`}>
        <CheckCircle size={22} weight={selected ? "fill" : "regular"} />
      </div>
      <div>
        <h3 className="font-semibold text-ink text-base">{school}</h3>
        <p className="text-ink-muted text-sm mt-1">{source}</p>
      </div>
    </div>
  );
}

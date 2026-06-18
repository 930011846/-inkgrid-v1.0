import Card from '@/components/Card'

interface Props { name: string; source: string; selected: boolean; onClick: () => void }
export default function StandardCard({ name, source, selected, onClick }: Props) {
  return (
    <Card selected={selected} onClick={onClick}>
      <h3 className="text-base font-semibold text-ink">{name}</h3>
      <p className="text-[13px] text-ink-muted mt-1">依据: {source}</p>
    </Card>
  )
}

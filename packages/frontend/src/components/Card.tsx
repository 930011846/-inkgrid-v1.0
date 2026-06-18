import { ReactNode } from 'react'

interface Props { selected?: boolean; onClick?: () => void; children: ReactNode }
export default function Card({ selected, onClick, children }: Props) {
  return (
    <button onClick={onClick}
      className={`w-full text-left p-5 rounded-card border transition-all duration-150 ${
        selected ? 'border-cinnabar shadow-[0_1px_8px_rgba(200,60,35,0.12)] bg-paper-light'
                 : 'border-[#E0D8C8] bg-paper-light hover:bg-paper-warm'}`}>
      {children}
    </button>
  )
}

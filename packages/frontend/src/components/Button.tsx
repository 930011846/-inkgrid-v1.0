import { ButtonHTMLAttributes } from 'react'

interface Props extends ButtonHTMLAttributes<HTMLButtonElement> {
  variant?: 'primary' | 'secondary'
}

export default function Button({ variant = 'primary', className = '', children, ...props }: Props) {
  const base = 'inline-flex items-center justify-center px-7 py-3.5 rounded-btn text-[15px] font-semibold transition-all duration-150 active:scale-97 disabled:opacity-40 disabled:cursor-not-allowed'
  const v = variant === 'secondary'
    ? 'border border-[#E0D8C8] text-ink-soft bg-white hover:bg-paper-warm'
    : 'bg-cinnabar text-white shadow-[0_2px_8px_rgba(200,60,35,0.25)] hover:brightness-110'
  return <button className={`${base} ${v} ${className}`} {...props}>{children}</button>
}

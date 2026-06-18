import { ReactNode } from "react";

interface Props {
  selected?: boolean;
  onClick?: () => void;
  children: ReactNode;
  className?: string;
}

export default function Card({ selected, onClick, children, className = "" }: Props) {
  const base = onClick ? (selected ? "card-selected" : "card-selectable") : "card";
  return (
    <div className={`${base} ${className}`} onClick={onClick}>
      {children}
    </div>
  );
}

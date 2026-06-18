import { ReactNode } from "react";

export default function Layout({ children }: { children: ReactNode }) {
  return (
    <div className="min-h-screen bg-paper">
      <header className="border-b border-border bg-white">
        <div className="max-w-3xl mx-auto px-6 py-4 flex items-center gap-3">
          <span className="text-xl font-serif font-bold text-ink tracking-tight">墨格</span>
          <span className="text-sm text-ink-muted font-mono">InkGrid</span>
        </div>
      </header>
      <main className="max-w-3xl mx-auto px-6 py-12 animate-fade-in">
        {children}
      </main>
    </div>
  );
}

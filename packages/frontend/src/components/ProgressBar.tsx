export default function ProgressBar({ progress }: { progress: number }) {
  return (
    <div className="w-full h-2 bg-paper-warm rounded-full overflow-hidden">
      <div className="h-full bg-cinnabar rounded-full transition-all duration-300" style={{ width: `${progress}%` }} />
    </div>
  )
}

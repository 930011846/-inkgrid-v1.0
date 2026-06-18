import { useNavigate } from 'react-router-dom'
import StepIndicator from '@/components/StepIndicator'
import Button from '@/components/Button'
import StandardCard from './StandardCard'
import { useStandards } from './useStandards'

export default function SelectStandardPage() {
  const navigate = useNavigate()
  const { schools, selected, setSelected, loading, error } = useStandards()

  return (
    <div className="max-w-md mx-auto px-6 py-10">
      <StepIndicator current={0} />
      <h1 className="text-[22px] font-bold mt-6 mb-2">选择排版标准</h1>
      <p className="text-ink-muted text-[15px] mb-6">选择你学校要求的论文格式规范</p>

      {loading && (
        <div className="text-center py-10">
          <div className="w-8 h-8 border-2 border-cinnabar border-t-transparent rounded-full animate-spin mx-auto mb-3" />
          <p className="text-ink-muted text-[14px]">加载学校列表...</p>
        </div>
      )}

      {error && (
        <div className="p-4 bg-cinnabar-light rounded-card mb-4">
          <p className="text-cinnabar text-[14px]">{error}</p>
          <button onClick={() => window.location.reload()} className="text-slate text-[13px] mt-2 underline">
            点击重试
          </button>
        </div>
      )}

      {!loading && !error && (
        <>
          <div className="space-y-3">
            {schools.map(s => (
              <StandardCard key={s.key} name={s.name} source={s.source}
                selected={selected === s.key} onClick={() => setSelected(s.key)} />
            ))}
          </div>
          <div className="mt-8">
            <Button disabled={!selected} onClick={() => navigate('/upload', { state: { school: selected } })}
              className="w-full">下一步：上传文件</Button>
          </div>
        </>
      )}
    </div>
  )
}

import { useNavigate } from 'react-router-dom'
import StepIndicator from '@/components/StepIndicator'
import Button from '@/components/Button'
import StandardCard from './StandardCard'
import { useStandards } from './useStandards'

export default function SelectStandardPage() {
  const navigate = useNavigate()
  const { schools, selected, setSelected } = useStandards()

  return (
    <div className="max-w-md mx-auto px-6 py-10">
      <StepIndicator current={0} />
      <h1 className="text-[22px] font-bold mt-6 mb-2">选择排版标准</h1>
      <p className="text-ink-muted text-[15px] mb-6">选择你学校要求的论文格式规范</p>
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
    </div>
  )
}

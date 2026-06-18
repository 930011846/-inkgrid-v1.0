import { useState, useEffect, useRef } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import StepIndicator from '@/components/StepIndicator'
import ProgressBar from '@/components/ProgressBar'
import { fetchTaskStatus } from '@/api/endpoints'

export default function FormattingPage() {
  const { taskId } = useParams<{ taskId: string }>()
  const navigate = useNavigate()
  const [progress, setProgress] = useState(0)
  const [stage, setStage] = useState('正在启动...')
  const [error, setError] = useState('')
  const pollRef = useRef<ReturnType<typeof setInterval>>()

  useEffect(() => {
    if (!taskId) return
    pollRef.current = setInterval(async () => {
      try {
        const status = await fetchTaskStatus(taskId)
        setProgress(status.progress)
        if (status.progress < 30) setStage('\ud83d\udcd6 读取论文结构...')
        else if (status.progress < 60) setStage('\ud83d\udd0d 分析段落并匹配规则...')
        else if (status.progress < 90) setStage('\u2728 应用格式规范...')
        else setStage('\ud83d\udcdd 生成差异报告...')

        if (status.state === 'completed') { clearInterval(pollRef.current); navigate(`/preview/${taskId}`) }
        else if (status.state === 'failed') { clearInterval(pollRef.current); setError(status.error || '排版失败，请重试') }
      } catch { /* ignore poll errors */ }
    }, 1000)
    return () => clearInterval(pollRef.current)
  }, [taskId, navigate])

  return (
    <div className="max-w-md mx-auto px-6 py-10 text-center">
      <StepIndicator current={2} />
      <h1 className="text-[22px] font-bold mt-6 mb-2">正在排版...</h1>
      <p className="text-ink-muted text-[15px] mb-8">{stage}</p>
      <div className="mb-6"><ProgressBar progress={progress} /></div>
      <p className="text-ink-soft text-[13px]">{progress}%</p>
      {error && (
        <div className="mt-6 p-4 bg-cinnabar-light rounded-card">
          <p className="text-cinnabar text-[14px]">{error}</p>
        </div>
      )}
    </div>
  )
}

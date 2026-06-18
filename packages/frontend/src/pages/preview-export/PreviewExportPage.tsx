import { useState, useEffect } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import StepIndicator from '@/components/StepIndicator'
import Button from '@/components/Button'
import DiffPanel from './DiffPanel'
import ComplianceBadge from './ComplianceBadge'
import { fetchTaskResult, downloadUrl } from '@/api/endpoints'

interface ResultData { state: string; diff: any[]; check: any[] }

export default function PreviewExportPage() {
  const { taskId } = useParams<{ taskId: string }>()
  const navigate = useNavigate()
  const [result, setResult] = useState<ResultData | null>(null)
  const [tab, setTab] = useState<'diff' | 'compliance'>('diff')

  useEffect(() => { if (taskId) fetchTaskResult(taskId).then(setResult) }, [taskId])

  if (!result) return <div className="max-w-md mx-auto px-6 py-10 text-center text-ink-muted">加载中...</div>

  return (
    <div className="max-w-md mx-auto px-6 py-10">
      <StepIndicator current={3} />
      <h1 className="text-[22px] font-bold mt-6 mb-2">排版完成</h1>
      <p className="text-ink-muted text-[15px] mb-6">格式已应用，查看变更并导出</p>
      <div className="flex gap-0 mb-4 border-b border-[#E0D8C8]">
        <button onClick={() => setTab('diff')}
          className={`px-4 py-2 text-[14px] font-medium ${tab === 'diff' ? 'text-cinnabar border-b-2 border-cinnabar' : 'text-ink-muted'}`}>
          格式变更
        </button>
        <button onClick={() => setTab('compliance')}
          className={`px-4 py-2 text-[14px] font-medium ${tab === 'compliance' ? 'text-cinnabar border-b-2 border-cinnabar' : 'text-ink-muted'}`}>
          合规检查
        </button>
      </div>
      {tab === 'diff' ? <DiffPanel entries={result.diff} /> : <ComplianceBadge items={result.check} />}
      <div className="mt-8 space-y-3">
        <Button onClick={() => { if (taskId) window.location.href = downloadUrl(taskId) }} className="w-full">下载 DOCX</Button>
        <Button variant="secondary" onClick={() => navigate('/')} className="w-full">重新排版</Button>
      </div>
    </div>
  )
}

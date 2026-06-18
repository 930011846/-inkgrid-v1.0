import { useState, useEffect } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import StepIndicator from '@/components/StepIndicator'
import Button from '@/components/Button'
import DiffPanel from './DiffPanel'
import ComplianceBadge from './ComplianceBadge'
import { fetchTaskResult, downloadUrl } from '@/api/endpoints'

interface ResultData {
  state: string
  diff: any[]
  check: any[]
  post_processing_hints?: string[]
}

export default function PreviewExportPage() {
  const { taskId } = useParams<{ taskId: string }>()
  const navigate = useNavigate()
  const [result, setResult] = useState<ResultData | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [tab, setTab] = useState<'diff' | 'compliance'>('diff')

  useEffect(() => {
    if (!taskId) return
    fetchTaskResult(taskId)
      .then(setResult)
      .catch(() => setError('无法获取排版结果，请返回重试'))
      .finally(() => setLoading(false))
  }, [taskId])

  if (loading) {
    return (
      <div className="max-w-md mx-auto px-6 py-10 text-center">
        <div className="w-8 h-8 border-2 border-cinnabar border-t-transparent rounded-full animate-spin mx-auto mb-3" />
        <p className="text-ink-muted text-[14px]">加载排版结果...</p>
      </div>
    )
  }

  if (error || !result) {
    return (
      <div className="max-w-md mx-auto px-6 py-10 text-center">
        <p className="text-cinnabar text-[15px] mb-4">{error || '加载失败'}</p>
        <Button variant="secondary" onClick={() => navigate('/')}>返回首页</Button>
      </div>
    )
  }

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

      {result.post_processing_hints && result.post_processing_hints.length > 0 && (
        <div className="mt-4 p-3 bg-slate-light rounded-btn border border-slate/20">
          <p className="text-[13px] text-slate font-medium mb-1">{'\u2139'} 温馨提示</p>
          {result.post_processing_hints.map((hint, i) => (
            <p key={i} className="text-[12px] text-ink-muted">{hint}</p>
          ))}
        </div>
      )}

      <div className="mt-8 space-y-3">
        <Button onClick={() => { if (taskId) window.location.href = downloadUrl(taskId) }} className="w-full">
          下载 DOCX
        </Button>
        <Button variant="secondary" onClick={() => navigate('/')} className="w-full">
          重新排版
        </Button>
      </div>
    </div>
  )
}

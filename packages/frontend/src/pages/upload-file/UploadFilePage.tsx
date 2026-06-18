import { useState, useRef } from 'react'
import { useNavigate, useLocation } from 'react-router-dom'
import StepIndicator from '@/components/StepIndicator'
import Button from '@/components/Button'
import { uploadPaper } from '@/api/endpoints'

export default function UploadFilePage() {
  const navigate = useNavigate()
  const location = useLocation()
  const school = (location.state as any)?.school || '国标默认'
  const [file, setFile] = useState<File | null>(null)
  const [uploading, setUploading] = useState(false)
  const [error, setError] = useState('')
  const inputRef = useRef<HTMLInputElement>(null)

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const f = e.target.files?.[0]
    if (f && f.name.endsWith('.docx')) { setFile(f); setError('') }
    else { setError('请选择 .docx 格式的 Word 文档') }
  }

  const handleUpload = async () => {
    if (!file) return
    setUploading(true)
    try {
      const { task_id } = await uploadPaper(file, school)
      navigate(`/formatting/${task_id}`)
    } catch { setError('上传失败，请重试') }
    finally { setUploading(false) }
  }

  return (
    <div className="max-w-md mx-auto px-6 py-10">
      <StepIndicator current={1} />
      <h1 className="text-[22px] font-bold mt-6 mb-2">上传论文</h1>
      <p className="text-ink-muted text-[15px] mb-6">选择你的 Word 论文文件（.docx）</p>
      <button onClick={() => inputRef.current?.click()}
        className="w-full border-2 border-dashed border-[#E0D8C8] rounded-card p-8 text-center hover:bg-paper-warm transition-colors">
        <div className="text-3xl mb-2">{'\ud83d\udcc4'}</div>
        <p className="text-ink-soft font-medium">{file ? file.name : '点击选择 .docx 文件'}</p>
        {file && <p className="text-ink-muted text-[13px] mt-1">{(file.size / 1024 / 1024).toFixed(1)} MB</p>}
        <p className="text-ink-muted text-[13px] mt-2">支持 Word 论文文档</p>
      </button>
      <input ref={inputRef} type="file" accept=".docx" onChange={handleFileChange} className="hidden" />
      {error && <p className="text-cinnabar text-[13px] mt-2">{error}</p>}
      <div className="mt-8">
        <Button disabled={!file || uploading} onClick={handleUpload} className="w-full">
          {uploading ? '上传中...' : '开始排版 \u2192'}
        </Button>
      </div>
    </div>
  )
}

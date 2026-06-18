import { Routes, Route, Navigate } from 'react-router-dom'
import SelectStandard from './pages/select-standard/SelectStandardPage'
import UploadFile from './pages/upload-file/UploadFilePage'
import Formatting from './pages/formatting/FormattingPage'
import PreviewExport from './pages/preview-export/PreviewExportPage'

export default function App() {
  return (
    <div className="min-h-screen bg-paper font-sans text-ink">
      <Routes>
        <Route path="/" element={<SelectStandard />} />
        <Route path="/select" element={<SelectStandard />} />
        <Route path="/upload" element={<UploadFile />} />
        <Route path="/formatting/:taskId" element={<Formatting />} />
        <Route path="/preview/:taskId" element={<PreviewExport />} />
        <Route path="/result/:taskId" element={<PreviewExport />} />
        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </div>
  )
}

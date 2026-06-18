import { Routes, Route, Navigate } from "react-router-dom";
import Layout from "@/components/Layout";
import SelectStandardPage from "@/pages/select-standard/SelectStandardPage";
import UploadFilePage from "@/pages/upload-file/UploadFilePage";
import FormattingPage from "@/pages/formatting/FormattingPage";
import PreviewExportPage from "@/pages/preview-export/PreviewExportPage";

export default function App() {
  return (
    <Layout>
      <Routes>
        <Route path="/" element={<Navigate to="/select" replace />} />
        <Route path="/select" element={<SelectStandardPage />} />
        <Route path="/upload" element={<UploadFilePage />} />
        <Route path="/formatting/:taskId" element={<FormattingPage />} />
        <Route path="/result/:taskId" element={<PreviewExportPage />} />
      </Routes>
    </Layout>
  );
}

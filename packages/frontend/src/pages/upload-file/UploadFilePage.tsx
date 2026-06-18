import { useState } from "react";
import { useLocation, useNavigate } from "react-router-dom";
import StepIndicator from "@/components/StepIndicator";
import Button from "@/components/Button";
import { api } from "@/api/endpoints";
import FileDropZone from "./FileDropZone";
import { FileDoc, X } from "@phosphor-icons/react";

export default function UploadFilePage() {
  const location = useLocation();
  const standard = (location.state as any)?.standard || "国标默认";
  const [file, setFile] = useState<File | null>(null);
  const [uploading, setUploading] = useState(false);
  const navigate = useNavigate();

  const handleUpload = async () => {
    if (!file) return;
    setUploading(true);
    try {
      const result = await api.uploadFile(file, standard);
      navigate(`/formatting/${result.task_id}`);
    } catch {
      setUploading(false);
    }
  };

  return (
    <div>
      <StepIndicator current={2} />
      <h2 className="text-2xl font-serif font-bold text-ink mb-2">上传论文文件</h2>
      <p className="text-ink-muted mb-8">标准: {standard}</p>
      {!file ? (
        <FileDropZone onFile={setFile} />
      ) : (
        <div className="space-y-6">
          <div className="card flex items-center gap-4">
            <FileDoc size={28} className="text-ink-soft" />
            <div className="flex-1 min-w-0">
              <p className="font-medium text-ink truncate">{file.name}</p>
              <p className="text-ink-muted text-sm">{(file.size / 1024 / 1024).toFixed(1)} MB</p>
            </div>
            <button onClick={() => setFile(null)} className="text-ink-muted hover:text-ink"><X size={20} /></button>
          </div>
          <Button fullWidth onClick={handleUpload} disabled={uploading}>
            {uploading ? "上传中..." : "开始排版"}
          </Button>
        </div>
      )}
    </div>
  );
}

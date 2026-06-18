import { useParams, useNavigate } from "react-router-dom";
import { useEffect, useState } from "react";
import StepIndicator from "@/components/StepIndicator";
import Button from "@/components/Button";
import DiffPanel from "./DiffPanel";
import { api } from "@/api/endpoints";

export default function PreviewExportPage() {
  const { taskId } = useParams<{ taskId: string }>();
  const navigate = useNavigate();
  const [diff, setDiff] = useState<any>(null);

  useEffect(() => {
    if (taskId) api.getTaskDiff(taskId).then(setDiff).catch(() => {});
  }, [taskId]);

  return (
    <div>
      <StepIndicator current={4} />
      <h2 className="text-2xl font-serif font-bold text-ink mb-2">排版完成</h2>
      <p className="text-ink-muted mb-8">格式已按标准应用，请预览并导出</p>

      {diff?.changes && <DiffPanel title="格式变更" changes={diff.changes.slice(0, 5)} />}

      <div className="flex gap-4 mt-8">
        <Button variant="secondary" fullWidth onClick={() => taskId && window.open(api.getExportUrl(taskId, "docx"))}>导出 DOCX</Button>
        <Button variant="secondary" fullWidth onClick={() => taskId && window.open(api.getExportUrl(taskId, "pdf"))}>导出 PDF</Button>
      </div>
      <div className="text-center mt-6">
        <button onClick={() => navigate("/select")} className="text-sm text-ink-muted hover:text-ink transition-colors">重新排版</button>
      </div>
    </div>
  );
}

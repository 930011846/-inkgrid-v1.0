import { useEffect, useState } from "react";
import { useParams, useNavigate } from "react-router-dom";
import StepIndicator from "@/components/StepIndicator";
import ProgressBar from "@/components/ProgressBar";
import ProgressStages from "./ProgressStages";
import { api, TaskStatus } from "@/api/endpoints";

export default function FormattingPage() {
  const { taskId } = useParams<{ taskId: string }>();
  const navigate = useNavigate();
  const [status, setStatus] = useState<TaskStatus | null>(null);

  useEffect(() => {
    if (!taskId) return;
    const poll = setInterval(async () => {
      try {
        const s = await api.getTaskStatus(taskId);
        setStatus(s);
        if (s.status === "completed") {
          clearInterval(poll);
          setTimeout(() => navigate(`/result/${taskId}`), 500);
        }
      } catch { /* ignore */ }
    }, 1500);
    return () => clearInterval(poll);
  }, [taskId, navigate]);

  const stages = [
    { label: "读取论文", done: (status?.progress ?? 0) >= 30, active: (status?.progress ?? 0) < 30 && status?.status === "processing" },
    { label: "分析结构", done: (status?.progress ?? 0) >= 60, active: (status?.progress ?? 0) >= 30 && (status?.progress ?? 0) < 60 },
    { label: "应用格式", done: (status?.progress ?? 0) >= 100, active: (status?.progress ?? 0) >= 60 && (status?.progress ?? 0) < 100 },
  ];

  return (
    <div>
      <StepIndicator current={3} />
      <h2 className="text-2xl font-serif font-bold text-ink mb-2">正在排版</h2>
      <p className="text-ink-muted mb-8">{status?.stage || "准备中..."}</p>
      <div className="space-y-6">
        <ProgressStages stages={stages} />
        <ProgressBar progress={status?.progress ?? 0} />
      </div>
    </div>
  );
}

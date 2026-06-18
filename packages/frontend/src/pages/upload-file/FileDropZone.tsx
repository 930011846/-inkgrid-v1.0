import { useCallback, useState, DragEvent } from "react";
import { FileDoc } from "@phosphor-icons/react";

interface Props {
  onFile: (file: File) => void;
}

export default function FileDropZone({ onFile }: Props) {
  const [dragging, setDragging] = useState(false);

  const handleDrop = useCallback((e: DragEvent) => {
    e.preventDefault();
    setDragging(false);
    const file = e.dataTransfer.files[0];
    if (file && file.name.endsWith(".docx")) onFile(file);
  }, [onFile]);

  return (
    <div
      className={`border-2 border-dashed rounded-card p-12 text-center transition-colors cursor-pointer ${dragging ? "border-ink bg-paper-warm" : "border-border hover:border-ink-muted"}`}
      onDragOver={(e) => { e.preventDefault(); setDragging(true); }}
      onDragLeave={() => setDragging(false)}
      onDrop={handleDrop}
      onClick={() => document.getElementById("file-input")?.click()}
    >
      <FileDoc size={40} className="mx-auto mb-4 text-ink-muted" />
      <p className="text-ink-soft font-medium">拖拽 .docx 文件到此处</p>
      <p className="text-ink-muted text-sm mt-1">或点击选择文件</p>
      <input id="file-input" type="file" accept=".docx" className="hidden" onChange={(e) => { const f = e.target.files?.[0]; if (f) onFile(f); }} />
    </div>
  );
}

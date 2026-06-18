import client from "./client";

export interface Standard {
  school: string;
  source: string;
}

export interface StandardsResponse {
  standards: Standard[];
  total: number;
}

export interface UploadResponse {
  task_id: string;
  filename: string;
  file_size: number;
  standard: string;
  status: string;
}

export interface TaskStatus {
  task_id: string;
  status: "pending" | "processing" | "completed" | "failed";
  progress: number;
  stage: string;
  error: string;
}

export const api = {
  getStandards: () => client.get<StandardsResponse>("/standards").then((r) => r.data),
  uploadFile: (file: File, standard: string) => {
    const form = new FormData();
    form.append("file", file);
    form.append("standard", standard);
    return client.post<UploadResponse>("/upload", form).then((r) => r.data);
  },
  getTaskStatus: (taskId: string) => client.get<TaskStatus>(`/tasks/${taskId}`).then((r) => r.data),
  getTaskDiff: (taskId: string) => client.get(`/tasks/${taskId}/diff`).then((r) => r.data),
  getExportUrl: (taskId: string, format: string = "docx") => `/api/v1/export/${taskId}?format=${format}`,
};

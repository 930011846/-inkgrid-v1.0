import apiClient from './client'

export interface SchoolItem { key: string; name: string; source: string }

export async function fetchSchools() {
  const { data } = await apiClient.get<{ schools: SchoolItem[] }>('/schools')
  return data
}

export async function uploadPaper(file: File, school: string) {
  const form = new FormData()
  form.append('file', file)
  form.append('school', school)
  const { data } = await apiClient.post('/papers/upload', form,
    { headers: { 'Content-Type': 'multipart/form-data' } })
  return data as { task_id: string; filename: string; size: number }
}

export async function fetchTaskStatus(taskId: string) {
  const { data } = await apiClient.get(`/papers/tasks/${taskId}`)
  return data as { task_id: string; state: string; progress: number; error: string }
}

export async function fetchTaskResult(taskId: string) {
  const { data } = await apiClient.get(`/papers/tasks/${taskId}/result`)
  return data as { task_id: string; state: string; diff: any[]; check: any[]; download_url: string }
}

export function downloadUrl(taskId: string) { return `/api/v1/papers/tasks/${taskId}/download` }

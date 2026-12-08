import axios from "axios";

const baseURL =
  import.meta.env.VITE_API_URL?.toString() || "http://127.0.0.1:8000";

const api = axios.create({
  baseURL,
  timeout: 120_000,
});

export interface HealthInfo {
  status: string;
  project: string;
  version: string;
  analysis_mode: "cloud" | "offline";
  cloud_llm_available: boolean;
  tagline?: string;
  features?: string[];
  docs?: Record<string, string>;
}

export async function fetchHealth(): Promise<HealthInfo> {
  const response = await api.get<HealthInfo>("/health");
  return response.data;
}

export async function uploadCV(file: File) {
  const formData = new FormData();
  formData.append("file", file);

  const response = await api.post("/upload/cv", formData, {
    headers: { "Content-Type": "multipart/form-data" },
  });

  return response.data;
}

export async function uploadJob(file: File) {
  const formData = new FormData();
  formData.append("file", file);

  const response = await api.post("/upload/job", formData, {
    headers: { "Content-Type": "multipart/form-data" },
  });

  return response.data;
}

export async function analyzeMatch() {
  const response = await api.post("/analyze/match");
  return response.data;
}

const API_BASE_URL = "http://127.0.0.1:8000";

export interface SymptomsResponse {
  total_symptoms: number;
  symptoms: string[];
}

export interface PredictionResponse {
  predicted_disease: string;
  selected_symptoms: string[];
  model: string;
}

export async function getSymptoms(): Promise<SymptomsResponse> {
  const response = await fetch(`${API_BASE_URL}/api/symptoms`);

  if (!response.ok) {
    throw new Error("Unable to load symptoms");
  }

  return response.json();
}

export async function predictDisease(
  symptoms: string[]
): Promise<PredictionResponse> {
  const response = await fetch(`${API_BASE_URL}/api/predict`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ symptoms }),
  });

  if (!response.ok) {
    throw new Error("Prediction request failed");
  }

  return response.json();
}


export interface ModelMetric {
  Model: string;
  Accuracy: number;
  Precision: number;
  Recall: number;
  "F1 Score": number;
}

export interface ModelPerformanceResponse {
  total_models: number;
  metrics: ModelMetric[];
}

export async function getModelPerformance(): Promise<ModelPerformanceResponse> {
  const response = await fetch(
    `${API_BASE_URL}/api/model-performance`
  );

  if (!response.ok) {
    throw new Error("Unable to load model performance");
  }

  return response.json();
}


export interface ModelReport {
  model: string;
  classification_report: boolean;
  confusion_matrix: boolean;
}

export interface ReportsResponse {
  total_models: number;
  reports: ModelReport[];
}

export async function getReports(): Promise<ReportsResponse> {
  const response = await fetch(`${API_BASE_URL}/api/reports`);

  if (!response.ok) {
    throw new Error("Unable to load reports");
  }

  return response.json();
}

export function getReportDownloadUrl(
  model: string,
  reportType: "classification" | "confusion_matrix"
): string {
  return `${API_BASE_URL}/api/reports/${model}/${reportType}`;
}

export interface ConfusionMatrixResponse {
  model: string;
  labels: string[];
  matrix: number[][];
}

export async function getConfusionMatrix(
  model: string
): Promise<ConfusionMatrixResponse> {
  const response = await fetch(
    `${API_BASE_URL}/api/confusion-matrix/${model}`
  );

  if (!response.ok) {
    throw new Error("Unable to load confusion matrix");
  }

  return response.json();
}


export async function getClassificationReport(
  model: string
): Promise<string> {
  const response = await fetch(
    `${API_BASE_URL}/api/classification-report/${model}`
  );

  if (!response.ok) {
    throw new Error("Unable to load classification report");
  }

  return response.text();
}

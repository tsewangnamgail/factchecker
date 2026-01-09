import type { AnalysisResult } from "@/types/analysis";

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL;

if (!API_BASE_URL) {
  // In production, ensure VITE_API_BASE_URL is set in your environment.
  // Example: VITE_API_BASE_URL="http://localhost:5000/api"
  // eslint-disable-next-line no-console
  console.warn(
    "VITE_API_BASE_URL is not set. Backend requests will fail until it is configured."
  );
}

interface BackendFactCheckResult {
  summary: string;
  verified_facts?: string[];
  conflicts?: string[];
  opinions_detected?: string[];
  bias_warnings?: string[];
  confidence_score?: number;
  confidence_explanation?: string;
  sources_used?: string[];
  missing_information?: string[];
  processing_time?: number;
}

interface BackendSourceInfo {
  url: string;
  source_name?: string;
  source_type?: string;
  title?: string;
  credibility_weight?: number;
  content_length?: number;
  status?: string;
}

interface BackendFactCheckResponse {
  success?: boolean;
  session_id?: string;
  result?: BackendFactCheckResult;
  sources?: BackendSourceInfo[];
  invalid_urls?: string[] | null;
  error?: string;
}

async function request<T>(path: string, options: RequestInit): Promise<T> {
  if (!API_BASE_URL) {
    throw new Error("API base URL is not configured (VITE_API_BASE_URL).");
  }

  const response = await fetch(`${API_BASE_URL}${path}`, {
    headers: {
      "Content-Type": "application/json",
      ...(options.headers || {}),
    },
    ...options,
  });

  let data: any = null;
  try {
    data = await response.json();
  } catch {
    // ignore JSON parse errors; handled below
  }

  if (!response.ok) {
    const message = data?.error || `Request failed with status ${response.status}`;
    throw new Error(message);
  }

  return data as T;
}

/**
 * Analyze a list of URLs using the backend fact-check API.
 *
 * Backend endpoint (inferred from Flask app):
 *   POST /api/fact-check
 *   Body: { "urls": string[] }
 */
export async function analyzeSources(urls: string[]): Promise<AnalysisResult> {
  const payload = await request<BackendFactCheckResponse>("/fact-check", {
    method: "POST",
    body: JSON.stringify({ urls }),
  });

  if (!payload.success || !payload.result) {
    throw new Error(payload.error || "Analysis failed. Please try again.");
  }

  const result = payload.result;
  const sources = payload.sources || [];

  const mapped: AnalysisResult = {
    summary: result.summary || "",
    verifiedFacts: result.verified_facts ?? [],
    conflictsDetected: result.conflicts ?? [],
    opinionsDetected: result.opinions_detected ?? [],
    biasWarnings: result.bias_warnings ?? [],
    confidenceScore: result.confidence_score ?? 0,
    confidenceExplanation: result.confidence_explanation ?? "",
    sources: sources.map((s) => ({
      name: s.source_name || s.url,
      url: s.url,
    })),
  };

  return mapped;
}


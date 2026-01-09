export interface AnalysisSource {
  name: string;
  url: string;
}

export interface AnalysisResult {
  summary: string;
  verifiedFacts: string[];
  conflictsDetected: string[];
  opinionsDetected: string[];
  biasWarnings: string[];
  confidenceScore: number;
  confidenceExplanation: string;
  sources: AnalysisSource[];
}


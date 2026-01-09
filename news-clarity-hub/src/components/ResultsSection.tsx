import { ArrowLeft } from "lucide-react";
import { Button } from "@/components/ui/button";
import ResultCard from "./ResultCard";
import ConfidenceScore from "./ConfidenceScore";
import SourcesList from "./SourcesList";

export interface AnalysisResult {
  summary: string;
  verifiedFacts: string[];
  conflictsDetected: string[];
  opinionsDetected: string[];
  biasWarnings: string[];
  confidenceScore: number;
  confidenceExplanation: string;
  sources: { name: string; url: string }[];
}

interface ResultsSectionProps {
  result: AnalysisResult;
  onBack: () => void;
}

const ResultsSection = ({ result, onBack }: ResultsSectionProps) => {
  return (
    <section className="w-full animate-fade-in">
      <div className="mb-8 flex items-center gap-4">
        <Button variant="ghost" size="sm" onClick={onBack} className="gap-2">
          <ArrowLeft className="h-4 w-4" />
          New Analysis
        </Button>
      </div>

      <div className="mx-auto max-w-4xl">
        <h2 className="font-serif text-2xl font-bold text-foreground sm:text-3xl">
          Fact-Checked Summary
        </h2>
        <p className="mt-2 text-muted-foreground">
          Analysis complete. Review the findings below.
        </p>

        <div className="mt-8 grid gap-6">
          {/* Main Summary */}
          <ResultCard
            variant="summary"
            title="Summary"
            content={result.summary}
          />

          {/* Two Column Layout for Details */}
          <div className="grid gap-6 md:grid-cols-2">
            {/* Verified Facts */}
            {result.verifiedFacts.length > 0 && (
              <ResultCard
                variant="verified"
                title="Verified Facts"
                items={result.verifiedFacts}
              />
            )}

            {/* Conflicts Detected */}
            {result.conflictsDetected.length > 0 && (
              <ResultCard
                variant="conflict"
                title="Conflicts Detected"
                items={result.conflictsDetected}
              />
            )}

            {/* Opinions Detected */}
            {result.opinionsDetected.length > 0 && (
              <ResultCard
                variant="opinion"
                title="Opinions Detected"
                items={result.opinionsDetected}
              />
            )}

            {/* Bias Warnings */}
            {result.biasWarnings.length > 0 && (
              <ResultCard
                variant="bias"
                title="Bias Warnings"
                items={result.biasWarnings}
              />
            )}
          </div>

          {/* Confidence Score and Sources */}
          <div className="grid gap-6 md:grid-cols-2">
            <ConfidenceScore
              score={result.confidenceScore}
              explanation={result.confidenceExplanation}
            />
            <SourcesList sources={result.sources} />
          </div>
        </div>
      </div>
    </section>
  );
};

export default ResultsSection;

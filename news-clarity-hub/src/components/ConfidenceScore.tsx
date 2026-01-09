interface ConfidenceScoreProps {
  score: number;
  explanation: string;
}

const ConfidenceScore = ({ score, explanation }: ConfidenceScoreProps) => {
  const getScoreColor = () => {
    if (score >= 75) return "text-success";
    if (score >= 50) return "text-warning";
    return "text-conflict";
  };

  const getProgressColor = () => {
    if (score >= 75) return "bg-success";
    if (score >= 50) return "bg-warning";
    return "bg-conflict";
  };

  const getScoreLabel = () => {
    if (score >= 75) return "High Confidence";
    if (score >= 50) return "Moderate Confidence";
    return "Low Confidence";
  };

  return (
    <div className="rounded-xl border border-border bg-card p-6 shadow-sm">
      <h3 className="font-serif text-lg font-semibold text-foreground">
        Confidence Score
      </h3>
      
      <div className="mt-4 flex items-center gap-4">
        <div className={`font-serif text-5xl font-bold ${getScoreColor()}`}>
          {score}
        </div>
        <div className="flex-1">
          <div className="mb-1 flex items-center justify-between">
            <span className={`text-sm font-medium ${getScoreColor()}`}>
              {getScoreLabel()}
            </span>
            <span className="text-sm text-muted-foreground">/100</span>
          </div>
          <div className="h-3 w-full overflow-hidden rounded-full bg-muted">
            <div
              className={`h-full transition-all duration-500 ${getProgressColor()}`}
              style={{ width: `${score}%` }}
            />
          </div>
        </div>
      </div>
      
      <p className="mt-4 text-sm leading-relaxed text-muted-foreground">
        {explanation}
      </p>
    </div>
  );
};

export default ConfidenceScore;

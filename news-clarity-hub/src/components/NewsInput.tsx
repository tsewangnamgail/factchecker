import { useState } from "react";
import { Loader2, Search, AlertCircle } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Textarea } from "@/components/ui/textarea";

interface NewsInputProps {
  onAnalyze: (links: string[]) => void;
  isLoading: boolean;
}

const NewsInput = ({ onAnalyze, isLoading }: NewsInputProps) => {
  const [inputValue, setInputValue] = useState("");
  const [error, setError] = useState("");

  const handleAnalyze = () => {
    setError("");
    
    const lines = inputValue
      .split("\n")
      .map((line) => line.trim())
      .filter((line) => line.length > 0);

    if (lines.length === 0) {
      setError("Please enter at least one news article or YouTube link to analyze.");
      return;
    }

    onAnalyze(lines);
  };

  return (
    <section className="w-full animate-fade-in">
      <div className="mx-auto max-w-3xl text-center">
        <h1 className="font-serif text-3xl font-bold tracking-tight text-foreground sm:text-4xl md:text-5xl">
          Verify News From Multiple Sources
        </h1>
        <p className="mt-4 text-lg text-muted-foreground">
          Paste article links and YouTube URLs to get an AI-powered, fact-checked summary
        </p>
      </div>

      <div className="mx-auto mt-10 max-w-2xl">
        <div className="rounded-xl border border-border bg-card p-6 shadow-sm">
          <label
            htmlFor="news-links"
            className="block text-sm font-medium text-foreground"
          >
            Paste news article links and YouTube links (one per line)
          </label>
          
          <Textarea
            id="news-links"
            value={inputValue}
            onChange={(e) => {
              setInputValue(e.target.value);
              setError("");
            }}
            placeholder={`https://www.example-news.com/article/12345\nhttps://www.youtube.com/watch?v=example123\nhttps://www.another-source.com/news/story`}
            className="mt-3 min-h-[160px] resize-none text-sm"
            disabled={isLoading}
          />

          {error && (
            <div className="mt-3 flex items-center gap-2 text-sm text-destructive">
              <AlertCircle className="h-4 w-4" />
              <span>{error}</span>
            </div>
          )}

          <Button
            onClick={handleAnalyze}
            disabled={isLoading}
            className="mt-4 w-full"
            size="lg"
          >
            {isLoading ? (
              <>
                <Loader2 className="mr-2 h-4 w-4 animate-spin-slow" />
                Analyzing Sources...
              </>
            ) : (
              <>
                <Search className="mr-2 h-4 w-4" />
                Analyze News
              </>
            )}
          </Button>
        </div>

        <p className="mt-4 text-center text-xs text-muted-foreground">
          Supports major news websites and YouTube video links
        </p>
      </div>
    </section>
  );
};

export default NewsInput;

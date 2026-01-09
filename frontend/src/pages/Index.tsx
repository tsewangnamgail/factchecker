import { useState } from "react";
import Header from "@/components/Header";
import Footer from "@/components/Footer";
import NewsInput from "@/components/NewsInput";
import ResultsSection from "@/components/ResultsSection";
import AboutSection from "@/components/AboutSection";
import type { AnalysisResult } from "@/types/analysis";
import { analyzeSources } from "@/services/api";

type AppView = "input" | "results" | "about";

const Index = () => {
  const [currentPage, setCurrentPage] = useState<"home" | "about">("home");
  const [currentView, setCurrentView] = useState<AppView>("input");
  const [isLoading, setIsLoading] = useState(false);
  const [result, setResult] = useState<AnalysisResult | null>(null);
  const [apiError, setApiError] = useState<string | null>(null);

  const handleNavigate = (page: "home" | "about") => {
    setCurrentPage(page);
    if (page === "about") {
      setCurrentView("about");
    } else {
      setCurrentView("input");
      setResult(null);
      setApiError(null);
    }
  };

  const handleAnalyze = async (links: string[]) => {
    setIsLoading(true);
    setApiError(null);

    try {
      const analysis = await analyzeSources(links);
      setResult(analysis);
      setCurrentView("results");
    } catch (error) {
      const message =
        error instanceof Error
          ? error.message
          : "Something went wrong while analyzing the sources.";
      setApiError(message);
      setCurrentView("input");
    } finally {
      setIsLoading(false);
    }
  };

  const handleBackToInput = () => {
    setCurrentView("input");
    setResult(null);
    setApiError(null);
  };

  return (
    <div className="flex min-h-screen flex-col bg-background">
      <Header currentPage={currentPage} onNavigate={handleNavigate} />
      
      <main className="flex-1">
        <div className="container mx-auto px-4 py-12 sm:px-6 lg:px-8">
          {apiError && (
            <div className="mb-6 rounded-md border border-destructive/40 bg-destructive/10 px-4 py-3 text-sm text-destructive">
              {apiError}
            </div>
          )}

          {currentView === "input" && (
            <NewsInput onAnalyze={handleAnalyze} isLoading={isLoading} />
          )}
          
          {currentView === "results" && result && (
            <ResultsSection result={result} onBack={handleBackToInput} />
          )}
          
          {currentView === "about" && <AboutSection />}
        </div>
      </main>
      
      <Footer />
    </div>
  );
};

export default Index;

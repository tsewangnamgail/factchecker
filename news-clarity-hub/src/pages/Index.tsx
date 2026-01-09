import { useState } from "react";
import Header from "@/components/Header";
import Footer from "@/components/Footer";
import NewsInput from "@/components/NewsInput";
import ResultsSection, { AnalysisResult } from "@/components/ResultsSection";
import AboutSection from "@/components/AboutSection";

// Mock data for demonstration
const mockResult: AnalysisResult = {
  summary:
    "The news story discusses recent developments in renewable energy adoption across European nations. Multiple sources confirm increased investment in solar and wind infrastructure, though there are varying perspectives on the timeline for achieving carbon neutrality goals. The core facts about investment figures are consistent across sources, with some disagreement on implementation strategies.",
  verifiedFacts: [
    "EU announced €500 billion investment in renewable energy infrastructure",
    "Solar panel installations increased by 45% in 2024 compared to 2023",
    "Germany leads European nations in wind energy capacity",
    "New regulations require all new buildings to include solar panels by 2027",
  ],
  conflictsDetected: [
    "Sources disagree on whether 2040 or 2050 is the realistic target for carbon neutrality",
    "Conflicting reports on job creation numbers: estimates range from 500,000 to 1.2 million",
  ],
  opinionsDetected: [
    "Industry experts quoted suggest current pace 'may not be sufficient'",
    "Political commentary on government commitment varies by source alignment",
  ],
  biasWarnings: [
    "Source A (Energy Industry Publication): May have pro-industry bias",
    "Source C (Environmental Blog): Shows strong advocacy stance",
  ],
  confidenceScore: 78,
  confidenceExplanation:
    "High confidence in core facts due to multiple source agreement. Score reduced due to conflicting timeline projections and some sources showing potential bias. Primary claims are well-documented with official EU publications.",
  sources: [
    { name: "Reuters Energy Report", url: "https://reuters.com/energy" },
    { name: "EU Commission Press Release", url: "https://ec.europa.eu/press" },
    { name: "BBC News Environment", url: "https://bbc.com/news/environment" },
    { name: "YouTube: Climate Analysis Channel", url: "https://youtube.com/watch?v=example" },
  ],
};

type AppView = "input" | "results" | "about";

const Index = () => {
  const [currentPage, setCurrentPage] = useState<"home" | "about">("home");
  const [currentView, setCurrentView] = useState<AppView>("input");
  const [isLoading, setIsLoading] = useState(false);
  const [result, setResult] = useState<AnalysisResult | null>(null);

  const handleNavigate = (page: "home" | "about") => {
    setCurrentPage(page);
    if (page === "about") {
      setCurrentView("about");
    } else {
      setCurrentView("input");
      setResult(null);
    }
  };

  const handleAnalyze = (links: string[]) => {
    setIsLoading(true);
    
    // Simulate API call with timeout
    setTimeout(() => {
      console.log("Analyzing links:", links);
      setResult(mockResult);
      setCurrentView("results");
      setIsLoading(false);
    }, 2500);
  };

  const handleBackToInput = () => {
    setCurrentView("input");
    setResult(null);
  };

  return (
    <div className="flex min-h-screen flex-col bg-background">
      <Header currentPage={currentPage} onNavigate={handleNavigate} />
      
      <main className="flex-1">
        <div className="container mx-auto px-4 py-12 sm:px-6 lg:px-8">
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

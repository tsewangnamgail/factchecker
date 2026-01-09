import { Shield, CheckCircle, Globe, Zap } from "lucide-react";

const AboutSection = () => {
  const features = [
    {
      icon: Globe,
      title: "Multi-Source Analysis",
      description:
        "Cross-references multiple news sources to identify consensus and discrepancies in reporting.",
    },
    {
      icon: CheckCircle,
      title: "Fact Verification",
      description:
        "Uses AI to separate verified facts from opinions and identify potential misinformation.",
    },
    {
      icon: Shield,
      title: "Bias Detection",
      description:
        "Identifies potential political or commercial bias in news coverage across different outlets.",
    },
    {
      icon: Zap,
      title: "Quick Analysis",
      description:
        "Get comprehensive fact-checking results in seconds, not hours of manual research.",
    },
  ];

  return (
    <section className="w-full animate-fade-in">
      <div className="mx-auto max-w-3xl text-center">
        <h1 className="font-serif text-3xl font-bold tracking-tight text-foreground sm:text-4xl">
          About FactChecker
        </h1>
        <p className="mt-4 text-lg leading-relaxed text-muted-foreground">
          FactChecker is an AI-powered tool designed to help you navigate the
          complex landscape of modern news. By analyzing multiple sources
          simultaneously, we provide you with a balanced, fact-checked summary
          of any story.
        </p>
      </div>

      <div className="mx-auto mt-12 grid max-w-4xl gap-6 sm:grid-cols-2">
        {features.map((feature, index) => (
          <div
            key={index}
            className="rounded-xl border border-border bg-card p-6 shadow-sm transition-all hover:shadow-md"
          >
            <feature.icon className="h-8 w-8 text-primary" />
            <h3 className="mt-4 font-serif text-lg font-semibold text-foreground">
              {feature.title}
            </h3>
            <p className="mt-2 text-sm leading-relaxed text-muted-foreground">
              {feature.description}
            </p>
          </div>
        ))}
      </div>

      <div className="mx-auto mt-12 max-w-2xl rounded-xl border border-border bg-muted/30 p-6 text-center">
        <h3 className="font-serif text-lg font-semibold text-foreground">
          How It Works
        </h3>
        <ol className="mt-4 space-y-3 text-left text-sm text-muted-foreground">
          <li className="flex gap-3">
            <span className="flex h-6 w-6 flex-shrink-0 items-center justify-center rounded-full bg-primary text-xs font-medium text-primary-foreground">
              1
            </span>
            <span>
              Paste links to news articles or YouTube videos you want to verify
            </span>
          </li>
          <li className="flex gap-3">
            <span className="flex h-6 w-6 flex-shrink-0 items-center justify-center rounded-full bg-primary text-xs font-medium text-primary-foreground">
              2
            </span>
            <span>
              Our AI analyzes content from multiple sources and cross-references
              facts
            </span>
          </li>
          <li className="flex gap-3">
            <span className="flex h-6 w-6 flex-shrink-0 items-center justify-center rounded-full bg-primary text-xs font-medium text-primary-foreground">
              3
            </span>
            <span>
              Receive a comprehensive report with verified facts, detected
              conflicts, and bias warnings
            </span>
          </li>
        </ol>
      </div>
    </section>
  );
};

export default AboutSection;

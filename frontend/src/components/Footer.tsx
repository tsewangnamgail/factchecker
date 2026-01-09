import { Shield } from "lucide-react";

const Footer = () => {
  return (
    <footer className="border-t border-border bg-muted/30">
      <div className="container mx-auto px-4 py-8 sm:px-6 lg:px-8">
        <div className="flex flex-col items-center justify-center gap-3 text-center">
          <div className="flex items-center gap-2">
            <img src="/logo.png" alt="FactChecker Logo" className="h-8 w-8 object-contain" />
            <span className="font-serif text-lg font-semibold text-foreground">
              FactChecker
            </span>
          </div>
          <p className="text-sm text-muted-foreground">
            AI-powered multi-source news verification
          </p>
        </div>
      </div>
    </footer>
  );
};

export default Footer;

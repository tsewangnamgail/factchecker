import { Shield } from "lucide-react";

interface HeaderProps {
  currentPage: "home" | "about";
  onNavigate: (page: "home" | "about") => void;
}

const Header = ({ currentPage, onNavigate }: HeaderProps) => {
  return (
    <header className="sticky top-0 z-50 w-full border-b border-border bg-background/95 backdrop-blur supports-[backdrop-filter]:bg-background/80">
      <div className="container mx-auto flex h-16 items-center justify-between px-4 sm:px-6 lg:px-8">
        <button
          onClick={() => onNavigate("home")}
          className="flex items-center gap-2 transition-opacity hover:opacity-80"
        >
          <img src="/logo.png" alt="FactChecker Logo" className="h-12 w-12 object-contain" />
          <span className="font-serif text-xl font-bold text-foreground">
            FactChecker
          </span>
        </button>

        <nav className="flex items-center gap-6">
          <button
            onClick={() => onNavigate("home")}
            className={`text-sm font-medium transition-colors hover:text-primary ${currentPage === "home" ? "text-primary" : "text-muted-foreground"
              }`}
          >
            Home
          </button>
          <button
            onClick={() => onNavigate("about")}
            className={`text-sm font-medium transition-colors hover:text-primary ${currentPage === "about" ? "text-primary" : "text-muted-foreground"
              }`}
          >
            About
          </button>
        </nav>
      </div>
    </header>
  );
};

export default Header;

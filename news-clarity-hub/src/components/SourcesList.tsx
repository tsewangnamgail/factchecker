import { ExternalLink } from "lucide-react";

interface Source {
  name: string;
  url: string;
}

interface SourcesListProps {
  sources: Source[];
}

const SourcesList = ({ sources }: SourcesListProps) => {
  return (
    <div className="rounded-xl border border-border bg-card p-6 shadow-sm">
      <h3 className="font-serif text-lg font-semibold text-foreground">
        Sources Used
      </h3>
      
      <ul className="mt-4 space-y-2">
        {sources.map((source, index) => (
          <li key={index}>
            <a
              href={source.url}
              target="_blank"
              rel="noopener noreferrer"
              className="group flex items-center gap-2 text-sm text-primary transition-colors hover:text-primary/80"
            >
              <ExternalLink className="h-4 w-4 flex-shrink-0" />
              <span className="group-hover:underline">{source.name}</span>
            </a>
          </li>
        ))}
      </ul>
    </div>
  );
};

export default SourcesList;

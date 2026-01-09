import { ReactNode } from "react";
import { CheckCircle2, AlertTriangle, MessageCircle, AlertCircle } from "lucide-react";

type CardVariant = "summary" | "verified" | "conflict" | "opinion" | "bias";

interface ResultCardProps {
  variant: CardVariant;
  title: string;
  items?: string[];
  content?: string;
  children?: ReactNode;
}

const variantConfig = {
  summary: {
    icon: null,
    borderClass: "border-primary/30",
    bgClass: "bg-primary/5",
    iconColor: "",
  },
  verified: {
    icon: CheckCircle2,
    borderClass: "border-success/30",
    bgClass: "bg-success/5",
    iconColor: "text-success",
  },
  conflict: {
    icon: AlertTriangle,
    borderClass: "border-conflict/30",
    bgClass: "bg-conflict/5",
    iconColor: "text-conflict",
  },
  opinion: {
    icon: MessageCircle,
    borderClass: "border-opinion/30",
    bgClass: "bg-opinion/5",
    iconColor: "text-opinion",
  },
  bias: {
    icon: AlertCircle,
    borderClass: "border-warning/30",
    bgClass: "bg-warning/5",
    iconColor: "text-warning",
  },
};

const ResultCard = ({ variant, title, items, content, children }: ResultCardProps) => {
  const config = variantConfig[variant];
  const Icon = config.icon;

  return (
    <div
      className={`rounded-xl border p-6 shadow-sm transition-all ${config.borderClass} ${config.bgClass}`}
    >
      <div className="flex items-center gap-2">
        {Icon && <Icon className={`h-5 w-5 ${config.iconColor}`} />}
        <h3 className="font-serif text-lg font-semibold text-foreground">
          {title}
        </h3>
      </div>

      {content && (
        <p className="mt-3 text-sm leading-relaxed text-foreground/90">
          {content}
        </p>
      )}

      {items && items.length > 0 && (
        <ul className="mt-3 space-y-2">
          {items.map((item, index) => (
            <li
              key={index}
              className="flex items-start gap-2 text-sm text-foreground/90"
            >
              <span className="mt-1.5 h-1.5 w-1.5 flex-shrink-0 rounded-full bg-current opacity-60" />
              <span>{item}</span>
            </li>
          ))}
        </ul>
      )}

      {children}
    </div>
  );
};

export default ResultCard;

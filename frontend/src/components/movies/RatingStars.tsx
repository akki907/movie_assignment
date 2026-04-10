import { Star } from "lucide-react";

import { cn } from "@/lib/utils";

const MAX = 5;

export function RatingStars({ rating }: { rating: number }) {
  const filled = Math.round((rating / 10) * MAX);
  return (
    <div className="flex items-center gap-0.5" aria-label={`Rating ${rating} out of 10`}>
      {Array.from({ length: MAX }, (_, i) => (
        <Star
          key={i}
          className={cn(
            "h-4 w-4",
            i < filled
              ? "fill-amber-400 text-amber-400"
              : "text-muted-foreground/40",
          )}
        />
      ))}
    </div>
  );
}

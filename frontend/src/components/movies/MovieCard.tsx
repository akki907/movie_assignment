import { Heart } from "lucide-react";
import { useState } from "react";
import { Link } from "react-router-dom";

import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import {
  Card,
  CardContent,
  CardDescription,
  CardFooter,
  CardHeader,
  CardTitle,
} from "@/components/ui/card";
import { useFavorites } from "@/hooks/useFavorites";
import type { Movie } from "@/types";

import { RatingStars } from "./RatingStars";

const FALLBACK_POSTER =
  "https://placehold.co/300x450?text=No+Poster";

export function MovieCard({ movie }: { movie: Movie }) {
  const { toggleFavorite, isFavorite } = useFavorites();
  const [posterSrc, setPosterSrc] = useState(
    movie.poster_url || FALLBACK_POSTER,
  );

  return (
    <Card className="group overflow-hidden transition-transform hover:scale-[1.02]">
      <CardHeader className="p-0">
        <div className="relative aspect-[2/3] w-full overflow-hidden bg-muted">
          <img
            src={posterSrc}
            alt=""
            className="h-full w-full object-cover"
            onError={() => setPosterSrc(FALLBACK_POSTER)}
          />
          <Button
            type="button"
            size="icon"
            variant="secondary"
            className="absolute right-2 top-2 rounded-full opacity-90"
            aria-label={isFavorite(movie.id) ? "Remove from favorites" : "Add to favorites"}
            onClick={() => toggleFavorite(movie.id)}
          >
            <Heart
              className={
                isFavorite(movie.id) ? "fill-red-500 text-red-500" : ""
              }
            />
          </Button>
        </div>
      </CardHeader>
      <CardContent className="space-y-2 pt-4">
        <CardTitle className="line-clamp-2 text-lg leading-tight">
          <Link
            to={`/movies/${movie.id}`}
            className="hover:underline"
          >
            {movie.title}
          </Link>
        </CardTitle>
        <CardDescription>
          {movie.release_year}
          {movie.runtime_minutes != null
            ? ` · ${movie.runtime_minutes} min`
            : ""}
        </CardDescription>
        <div className="flex flex-wrap gap-1">
          {movie.genres.slice(0, 4).map((g) => (
            <Badge key={g.id} variant="secondary">
              {g.name}
            </Badge>
          ))}
        </div>
        <RatingStars rating={movie.rating} />
      </CardContent>
      <CardFooter className="flex flex-col items-start gap-1 border-t pt-4">
        <span className="text-xs text-muted-foreground">Director</span>
        <Link
          to={`/directors/${movie.director.id}`}
          className="text-sm font-medium text-primary hover:underline"
        >
          {movie.director.name}
        </Link>
      </CardFooter>
    </Card>
  );
}

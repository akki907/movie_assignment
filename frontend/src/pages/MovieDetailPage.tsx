import { useQuery } from "@tanstack/react-query";
import { ChevronLeft } from "lucide-react";
import { Link, useParams } from "react-router-dom";

import { fetchMovieById } from "@/api/movies";
import { ActorCard } from "@/components/actors/ActorCard";
import { ErrorMessage } from "@/components/common/ErrorMessage";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { ScrollArea, ScrollBar } from "@/components/ui/scroll-area";
import { Separator } from "@/components/ui/separator";
import { Avatar, AvatarFallback, AvatarImage } from "@/components/ui/avatar";
import { RatingStars } from "@/components/movies/RatingStars";
import { Skeleton } from "@/components/ui/skeleton";

const FALLBACK_POSTER =
  "https://placehold.co/400x600?text=No+Poster";

export function MovieDetailPage() {
  const { id } = useParams<{ id: string }>();
  const movieId = id ? Number(id) : NaN;

  const { data, isLoading, isError, error, refetch } = useQuery({
    queryKey: ["movie", movieId],
    queryFn: () => fetchMovieById(movieId),
    enabled: Number.isFinite(movieId),
    staleTime: 60_000,
  });

  if (!Number.isFinite(movieId)) {
    return (
      <div className="mx-auto max-w-4xl px-4 py-8">
        <ErrorMessage message="Invalid movie id." />
      </div>
    );
  }

  if (isLoading) {
    return (
      <div className="mx-auto max-w-5xl space-y-8 px-4 py-8">
        <Skeleton className="h-10 w-32" />
        <div className="grid gap-8 md:grid-cols-[minmax(0,300px),1fr]">
          <Skeleton className="aspect-[2/3] w-full" />
          <div className="space-y-4">
            <Skeleton className="h-10 w-3/4" />
            <Skeleton className="h-6 w-1/2" />
            <Skeleton className="h-24 w-full" />
          </div>
        </div>
      </div>
    );
  }

  if (isError || !data) {
    return (
      <div className="mx-auto max-w-4xl px-4 py-8">
        <ErrorMessage
          message={
            error instanceof Error
              ? error.message
              : "Movie not found or unavailable."
          }
          onRetry={() => void refetch()}
        />
      </div>
    );
  }

  const movie = data;
  const ratingColor =
    movie.rating >= 8
      ? "default"
      : movie.rating >= 6.5
        ? "secondary"
        : "outline";

  return (
    <div className="mx-auto max-w-5xl space-y-8 px-4 py-8">
      <Button variant="ghost" size="sm" asChild className="-ml-2">
        <Link to="/">
          <ChevronLeft className="mr-1 h-4 w-4" />
          Back
        </Link>
      </Button>

      <section className="grid gap-8 md:grid-cols-[minmax(0,280px),1fr] lg:grid-cols-[minmax(0,320px),1fr]">
        <div className="overflow-hidden rounded-lg border bg-card shadow-sm">
          <img
            src={movie.poster_url || FALLBACK_POSTER}
            alt=""
            className="aspect-[2/3] w-full object-cover"
            onError={(e) => {
              (e.target as HTMLImageElement).src = FALLBACK_POSTER;
            }}
          />
        </div>
        <div className="space-y-4">
          <div className="flex flex-wrap items-start gap-3">
            <h1 className="text-3xl font-bold tracking-tight">{movie.title}</h1>
            <Badge variant={ratingColor}>{movie.rating.toFixed(1)} / 10</Badge>
          </div>
          <p className="text-muted-foreground">
            {movie.release_year}
            {movie.runtime_minutes != null
              ? ` · ${movie.runtime_minutes} min`
              : ""}
          </p>
          <div className="flex flex-wrap gap-2">
            {movie.genres.map((g) => (
              <Badge key={g.id} variant="secondary">
                {g.name}
              </Badge>
            ))}
          </div>
          <RatingStars rating={movie.rating} />
          {movie.synopsis ? (
            <p className="leading-relaxed text-muted-foreground">{movie.synopsis}</p>
          ) : null}
        </div>
      </section>

      <Separator />

      <section className="space-y-4">
        <h2 className="text-xl font-semibold">Director</h2>
        <div className="flex items-center gap-4">
          <Avatar className="h-16 w-16">
            <AvatarImage src={movie.director.photo_url ?? undefined} alt="" />
            <AvatarFallback>
              {movie.director.name
                .split(" ")
                .map((n) => n[0])
                .join("")
                .slice(0, 2)
                .toUpperCase()}
            </AvatarFallback>
          </Avatar>
          <div>
            <Link
              to={`/directors/${movie.director.id}`}
              className="text-lg font-medium hover:underline"
            >
              {movie.director.name}
            </Link>
            {movie.director.birth_year != null ? (
              <p className="text-sm text-muted-foreground">
                Born {movie.director.birth_year}
              </p>
            ) : null}
          </div>
        </div>
      </section>

      <Separator />

      <section className="space-y-4">
        <h2 className="text-xl font-semibold">Cast</h2>
        <ScrollArea className="w-full whitespace-nowrap pb-4">
          <div className="flex w-max gap-4 pb-2">
            {movie.actors.map((a) => (
              <div key={a.id} className="w-[220px] shrink-0">
                <ActorCard actor={a} />
              </div>
            ))}
          </div>
          <ScrollBar orientation="horizontal" />
        </ScrollArea>
      </section>
    </div>
  );
}

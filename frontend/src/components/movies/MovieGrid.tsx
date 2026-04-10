import type { Movie } from "@/types";

import { LoadingCard } from "../common/LoadingCard";

import { MovieCard } from "./MovieCard";

export function MovieGrid({
  movies,
  isLoading,
}: {
  movies: Movie[];
  isLoading: boolean;
}) {
  if (isLoading) {
    return (
      <div className="grid gap-6 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4">
        {Array.from({ length: 8 }).map((_, i) => (
          <LoadingCard key={i} />
        ))}
      </div>
    );
  }

  return (
    <div className="grid gap-6 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4">
      {movies.map((m) => (
        <MovieCard key={m.id} movie={m} />
      ))}
    </div>
  );
}

import { useCallback, useMemo } from "react";
import { useSearchParams } from "react-router-dom";

import { fetchGenresWithCounts } from "@/api/genres";
import { EmptyState } from "@/components/common/EmptyState";
import { ErrorMessage } from "@/components/common/ErrorMessage";
import { MovieFilters } from "@/components/movies/MovieFilters";
import { MovieGrid } from "@/components/movies/MovieGrid";
import { useActors } from "@/hooks/useActors";
import { useDirectors } from "@/hooks/useDirectors";
import type { ListMoviesParams } from "@/api/movies";
import { useMovies } from "@/hooks/useMovies";
import type { MovieFiltersState } from "@/types";
import { useQuery } from "@tanstack/react-query";
import { Film } from "lucide-react";

const YEARS = Array.from({ length: 2024 - 1994 + 1 }, (_, i) => 2024 - i);

function parseFilters(params: URLSearchParams): MovieFiltersState {
  return {
    search: params.get("search") ?? "",
    genreId: params.get("genre_id") ?? "",
    directorId: params.get("director_id") ?? "",
    actorId: params.get("actor_id") ?? "",
    releaseYear: params.get("release_year") ?? "",
  };
}

function filtersToParams(f: MovieFiltersState): URLSearchParams {
  const p = new URLSearchParams();
  if (f.search) p.set("search", f.search);
  if (f.genreId) p.set("genre_id", f.genreId);
  if (f.directorId) p.set("director_id", f.directorId);
  if (f.actorId) p.set("actor_id", f.actorId);
  if (f.releaseYear) p.set("release_year", f.releaseYear);
  return p;
}

export function HomePage() {
  const [searchParams, setSearchParams] = useSearchParams();

  const filters = useMemo(
    () => parseFilters(searchParams),
    [searchParams],
  );

  const setFilters = useCallback(
    (next: MovieFiltersState) => {
      setSearchParams(filtersToParams(next), { replace: true });
    },
    [setSearchParams],
  );

  const listParams = useMemo((): ListMoviesParams => {
    const p: ListMoviesParams = {};
    if (filters.search) p.search = filters.search;
    if (filters.genreId) p.genre_id = Number(filters.genreId);
    if (filters.directorId) p.director_id = Number(filters.directorId);
    if (filters.actorId) p.actor_id = Number(filters.actorId);
    if (filters.releaseYear) p.release_year = Number(filters.releaseYear);
    return p;
  }, [filters]);

  const { data: genresWithCounts = [], isLoading: genresLoading } = useQuery({
    queryKey: ["genres", "counts"],
    queryFn: fetchGenresWithCounts,
    staleTime: 60_000,
  });

  const genres = genresWithCounts.map((g) => ({
    id: g.id,
    name: g.name,
    slug: g.slug,
  }));

  const { data: directors = [] } = useDirectors({ limit: 500 });
  const { data: actors = [] } = useActors({ limit: 500 });

  const {
    data: movies = [],
    isLoading,
    isError,
    error,
    refetch,
  } = useMovies(listParams);

  return (
    <div className="mx-auto max-w-7xl space-y-8 px-4 py-8">
      <div>
        <h1 className="text-3xl font-bold tracking-tight">Discover movies</h1>
        <p className="mt-1 text-muted-foreground">
          Filter by genre, director, year, or actor. Search updates instantly.
        </p>
      </div>

      <MovieFilters
        filters={filters}
        onChange={setFilters}
        genres={genres}
        directors={directors}
        actors={actors}
        years={YEARS}
      />

      {isError ? (
        <ErrorMessage
          message={
            error instanceof Error ? error.message : "Unable to load movies."
          }
          onRetry={() => void refetch()}
        />
      ) : null}

      {!isError && !isLoading && movies.length === 0 ? (
        <EmptyState
          icon={Film}
          title="No movies found"
          message="Try adjusting your filters or search terms."
        />
      ) : (
        <MovieGrid movies={movies} isLoading={isLoading || genresLoading} />
      )}
    </div>
  );
}

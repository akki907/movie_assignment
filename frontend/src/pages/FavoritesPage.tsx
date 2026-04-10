import { useQueries } from "@tanstack/react-query";
import { Heart } from "lucide-react";
import { Link } from "react-router-dom";

import { fetchMovieById } from "@/api/movies";
import { EmptyState } from "@/components/common/EmptyState";
import { ErrorMessage } from "@/components/common/ErrorMessage";
import { MovieGrid } from "@/components/movies/MovieGrid";
import { Button } from "@/components/ui/button";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { useFavorites } from "@/hooks/useFavorites";

export function FavoritesPage() {
  const { favoriteIds } = useFavorites();

  const results = useQueries({
    queries: favoriteIds.map((id) => ({
      queryKey: ["movie", id] as const,
      queryFn: () => fetchMovieById(id),
      staleTime: 60_000,
    })),
  });

  const isLoading = results.some((r) => r.isLoading);
  const isError = results.some((r) => r.isError);
  const firstError = results.find((r) => r.error)?.error;
  const refetchAll = () => {
    void Promise.all(results.map((r) => r.refetch()));
  };

  const movies = results
    .map((r) => r.data)
    .filter((m): m is NonNullable<typeof m> => m != null);

  if (favoriteIds.length === 0) {
    return (
      <div className="mx-auto max-w-3xl px-4 py-16">
        <EmptyState
          icon={Heart}
          title="No favorites yet"
          message="Save movies from the home page with the heart button."
          action={
            <Button asChild>
              <Link to="/">Browse movies</Link>
            </Button>
          }
        />
      </div>
    );
  }

  if (isError) {
    return (
      <div className="mx-auto max-w-3xl px-4 py-8">
        <ErrorMessage
          message={
            firstError instanceof Error
              ? firstError.message
              : "Could not load favorite movies."
          }
          onRetry={refetchAll}
        />
      </div>
    );
  }

  return (
    <div className="mx-auto max-w-7xl space-y-6 px-4 py-8">
      <h1 className="text-3xl font-bold">Favorites</h1>
      <Tabs defaultValue="movies" className="w-full">
        <TabsList>
          <TabsTrigger value="movies">Movies</TabsTrigger>
        </TabsList>
        <TabsContent value="movies" className="mt-6">
          <MovieGrid movies={movies} isLoading={isLoading} />
        </TabsContent>
      </Tabs>
    </div>
  );
}

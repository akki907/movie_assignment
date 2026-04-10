import { useQuery } from "@tanstack/react-query";

import { fetchMovieById, fetchMovies, type ListMoviesParams } from "@/api/movies";

const STALE_MS = 60_000;

export function useMovies(params: ListMoviesParams = {}) {
  return useQuery({
    queryKey: ["movies", params],
    queryFn: () => fetchMovies(params),
    staleTime: STALE_MS,
  });
}

export function useMovie(id: number | undefined) {
  return useQuery({
    queryKey: ["movie", id],
    queryFn: () => {
      if (id === undefined) throw new Error("missing id");
      return fetchMovieById(id);
    },
    enabled: id !== undefined,
    staleTime: STALE_MS,
  });
}

import type { Movie } from "@/types";

import { apiClient } from "./client";

export interface ListMoviesParams {
  genre_id?: number;
  director_id?: number;
  actor_id?: number;
  release_year?: number;
  search?: string;
  skip?: number;
  limit?: number;
}

export async function fetchMovies(
  params: ListMoviesParams = {},
): Promise<Movie[]> {
  const { data } = await apiClient.get<Movie[]>("/api/v1/movies", { params });
  return data;
}

export async function fetchMovieById(id: number): Promise<Movie> {
  const { data } = await apiClient.get<Movie>(`/api/v1/movies/${id}`);
  return data;
}

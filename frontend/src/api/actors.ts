import type { Actor } from "@/types";

import { apiClient } from "./client";

export interface ListActorsParams {
  movie_id?: number;
  genre_id?: number;
  search?: string;
  skip?: number;
  limit?: number;
}

export async function fetchActors(
  params: ListActorsParams = {},
): Promise<Actor[]> {
  const { data } = await apiClient.get<Actor[]>("/api/v1/actors", { params });
  return data;
}

export async function fetchActorById(id: number): Promise<Actor> {
  const { data } = await apiClient.get<Actor>(`/api/v1/actors/${id}`);
  return data;
}

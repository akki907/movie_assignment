import type { GenreDetailResponse, GenreWithCount } from "@/types";

import { apiClient } from "./client";

export async function fetchGenresWithCounts(): Promise<GenreWithCount[]> {
  const { data } = await apiClient.get<GenreWithCount[]>("/api/v1/genres");
  return data;
}

export async function fetchGenreDetail(
  id: number,
  params: { skip?: number; limit?: number } = {},
): Promise<GenreDetailResponse> {
  const { data } = await apiClient.get<GenreDetailResponse>(
    `/api/v1/genres/${id}`,
    { params },
  );
  return data;
}

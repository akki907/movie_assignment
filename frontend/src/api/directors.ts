import type { Director } from "@/types";

import { apiClient } from "./client";

export interface ListDirectorsParams {
  search?: string;
  skip?: number;
  limit?: number;
}

export async function fetchDirectors(
  params: ListDirectorsParams = {},
): Promise<Director[]> {
  const { data } = await apiClient.get<Director[]>("/api/v1/directors", {
    params,
  });
  return data;
}

export async function fetchDirectorById(id: number): Promise<Director> {
  const { data } = await apiClient.get<Director>(`/api/v1/directors/${id}`);
  return data;
}

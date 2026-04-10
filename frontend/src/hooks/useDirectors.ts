import { useQuery } from "@tanstack/react-query";

import {
  fetchDirectorById,
  fetchDirectors,
  type ListDirectorsParams,
} from "@/api/directors";

const STALE_MS = 60_000;

export function useDirectors(params: ListDirectorsParams = {}) {
  return useQuery({
    queryKey: ["directors", params],
    queryFn: () => fetchDirectors(params),
    staleTime: STALE_MS,
  });
}

export function useDirector(id: number | undefined) {
  return useQuery({
    queryKey: ["director", id],
    queryFn: () => {
      if (id === undefined) throw new Error("missing id");
      return fetchDirectorById(id);
    },
    enabled: id !== undefined,
    staleTime: STALE_MS,
  });
}

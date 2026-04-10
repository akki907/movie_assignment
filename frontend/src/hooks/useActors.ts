import { useQuery } from "@tanstack/react-query";

import { fetchActorById, fetchActors, type ListActorsParams } from "@/api/actors";

const STALE_MS = 60_000;

export function useActors(params: ListActorsParams = {}) {
  return useQuery({
    queryKey: ["actors", params],
    queryFn: () => fetchActors(params),
    staleTime: STALE_MS,
  });
}

export function useActor(id: number | undefined) {
  return useQuery({
    queryKey: ["actor", id],
    queryFn: () => {
      if (id === undefined) throw new Error("missing id");
      return fetchActorById(id);
    },
    enabled: id !== undefined,
    staleTime: STALE_MS,
  });
}

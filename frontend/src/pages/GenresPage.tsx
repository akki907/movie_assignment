import { useQuery } from "@tanstack/react-query";
import { useNavigate } from "react-router-dom";

import { fetchGenresWithCounts } from "@/api/genres";
import { ErrorMessage } from "@/components/common/ErrorMessage";
import { Badge } from "@/components/ui/badge";
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from "@/components/ui/card";
import { Skeleton } from "@/components/ui/skeleton";

export function GenresPage() {
  const navigate = useNavigate();
  const { data, isLoading, isError, error, refetch } = useQuery({
    queryKey: ["genres", "counts"],
    queryFn: fetchGenresWithCounts,
    staleTime: 60_000,
  });

  if (isError) {
    return (
      <div className="mx-auto max-w-5xl px-4 py-8">
        <ErrorMessage
          message={
            error instanceof Error ? error.message : "Failed to load genres."
          }
          onRetry={() => void refetch()}
        />
      </div>
    );
  }

  if (isLoading) {
    return (
      <div className="mx-auto grid max-w-5xl gap-4 px-4 py-8 sm:grid-cols-2 lg:grid-cols-3">
        {Array.from({ length: 8 }).map((_, i) => (
          <Skeleton key={i} className="h-32 w-full rounded-lg" />
        ))}
      </div>
    );
  }

  return (
    <div className="mx-auto max-w-5xl space-y-6 px-4 py-8">
      <div>
        <h1 className="text-3xl font-bold">Genres</h1>
        <p className="mt-1 text-muted-foreground">
          Browse by genre. Click a card to filter the home page.
        </p>
      </div>
      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
        {data?.map((g) => (
          <button
            key={g.id}
            type="button"
            className="text-left"
            onClick={() => navigate(`/?genre_id=${g.id}`)}
          >
            <Card className="h-full transition-colors hover:bg-accent/30">
              <CardHeader className="flex flex-row items-center justify-between space-y-0">
                <CardTitle className="text-lg">{g.name}</CardTitle>
                <Badge variant="secondary">{g.movie_count} films</Badge>
              </CardHeader>
              <CardContent>
                <CardDescription className="font-mono text-xs">
                  {g.slug}
                </CardDescription>
              </CardContent>
            </Card>
          </button>
        ))}
      </div>
    </div>
  );
}

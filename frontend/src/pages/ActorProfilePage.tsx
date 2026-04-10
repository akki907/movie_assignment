import { useQuery } from "@tanstack/react-query";
import { Link, useParams } from "react-router-dom";

import { fetchActorById } from "@/api/actors";
import { ErrorMessage } from "@/components/common/ErrorMessage";
import { MovieGrid } from "@/components/movies/MovieGrid";
import { Avatar, AvatarFallback, AvatarImage } from "@/components/ui/avatar";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Skeleton } from "@/components/ui/skeleton";

export function ActorProfilePage() {
  const { id } = useParams<{ id: string }>();
  const actorId = id ? Number(id) : NaN;

  const { data, isLoading, isError, error, refetch } = useQuery({
    queryKey: ["actor", actorId],
    queryFn: () => fetchActorById(actorId),
    enabled: Number.isFinite(actorId),
    staleTime: 60_000,
  });

  if (!Number.isFinite(actorId)) {
    return (
      <div className="mx-auto max-w-4xl px-4 py-8">
        <ErrorMessage message="Invalid actor id." />
      </div>
    );
  }

  if (isLoading) {
    return (
      <div className="mx-auto max-w-5xl space-y-8 px-4 py-8">
        <div className="flex flex-col items-center gap-4 md:flex-row md:items-start">
          <Skeleton className="h-32 w-32 rounded-full" />
          <div className="flex-1 space-y-2">
            <Skeleton className="h-8 w-48" />
            <Skeleton className="h-4 w-24" />
            <Skeleton className="h-20 w-full" />
          </div>
        </div>
      </div>
    );
  }

  if (isError || !data) {
    return (
      <div className="mx-auto max-w-4xl px-4 py-8">
        <ErrorMessage
          message={
            error instanceof Error ? error.message : "Actor not found."
          }
          onRetry={() => void refetch()}
        />
      </div>
    );
  }

  const actor = data;
  const movies = actor.movies ?? [];

  return (
    <div className="mx-auto max-w-5xl space-y-8 px-4 py-8">
      <div className="flex flex-col items-center gap-6 text-center md:flex-row md:items-start md:text-left">
        <Avatar className="h-36 w-36 border-2 border-border">
          <AvatarImage src={actor.photo_url ?? undefined} alt="" />
          <AvatarFallback className="text-2xl">
            {actor.name
              .split(" ")
              .map((n) => n[0])
              .join("")
              .slice(0, 2)
              .toUpperCase()}
          </AvatarFallback>
        </Avatar>
        <div className="flex-1 space-y-2">
          <h1 className="text-3xl font-bold">{actor.name}</h1>
          {actor.birth_year != null ? (
            <p className="text-muted-foreground">Born {actor.birth_year}</p>
          ) : null}
          {actor.bio ? (
            <p className="max-w-3xl leading-relaxed text-muted-foreground">
              {actor.bio}
            </p>
          ) : null}
        </div>
      </div>

      <Tabs defaultValue="filmography" className="w-full">
        <TabsList>
          <TabsTrigger value="filmography">Filmography</TabsTrigger>
        </TabsList>
        <TabsContent value="filmography" className="mt-6">
          {movies.length === 0 ? (
            <p className="text-muted-foreground">No movies listed.</p>
          ) : (
            <MovieGrid movies={movies} isLoading={false} />
          )}
        </TabsContent>
      </Tabs>

      <p className="text-center text-sm text-muted-foreground">
        <Link to="/" className="hover:underline">
          Back to home
        </Link>
      </p>
    </div>
  );
}

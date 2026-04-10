import { Link } from "react-router-dom";

import { Avatar, AvatarFallback, AvatarImage } from "@/components/ui/avatar";
import { Card, CardContent, CardHeader } from "@/components/ui/card";
import type { Actor } from "@/types";

function initials(name: string) {
  return name
    .split(" ")
    .map((p) => p[0])
    .join("")
    .slice(0, 2)
    .toUpperCase();
}

export function ActorCard({ actor }: { actor: Actor }) {
  const bio =
    actor.bio && actor.bio.length > 120
      ? `${actor.bio.slice(0, 120)}…`
      : actor.bio;

  return (
    <Link to={`/actors/${actor.id}`}>
      <Card className="h-full transition-colors hover:bg-accent/30">
        <CardHeader className="flex flex-row items-center gap-4 space-y-0">
          <Avatar className="h-14 w-14">
            <AvatarImage src={actor.photo_url ?? undefined} alt="" />
            <AvatarFallback>{initials(actor.name)}</AvatarFallback>
          </Avatar>
          <div className="min-w-0 flex-1">
            <h3 className="font-semibold leading-tight">{actor.name}</h3>
            {actor.birth_year != null ? (
              <p className="text-sm text-muted-foreground">{actor.birth_year}</p>
            ) : null}
          </div>
        </CardHeader>
        {bio ? (
          <CardContent>
            <p className="line-clamp-3 text-sm text-muted-foreground">{bio}</p>
          </CardContent>
        ) : null}
      </Card>
    </Link>
  );
}

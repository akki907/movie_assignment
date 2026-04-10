import { Link } from "react-router-dom";

import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import type { Director } from "@/types";

export function DirectorCard({ director }: { director: Director }) {
  return (
    <Link to={`/directors/${director.id}`}>
      <Card className="h-full transition-colors hover:bg-accent/30">
        <CardHeader>
          <CardTitle className="text-lg">{director.name}</CardTitle>
          {director.birth_year != null ? (
            <p className="text-sm text-muted-foreground">{director.birth_year}</p>
          ) : null}
        </CardHeader>
        {director.bio ? (
          <CardContent>
            <p className="line-clamp-4 text-sm text-muted-foreground">
              {director.bio}
            </p>
          </CardContent>
        ) : null}
      </Card>
    </Link>
  );
}

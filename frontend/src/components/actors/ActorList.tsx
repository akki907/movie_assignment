import type { Actor } from "@/types";

import { ActorCard } from "./ActorCard";

export function ActorList({ actors }: { actors: Actor[] }) {
  return (
    <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
      {actors.map((a) => (
        <ActorCard key={a.id} actor={a} />
      ))}
    </div>
  );
}

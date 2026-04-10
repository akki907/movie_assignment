import { Search } from "lucide-react";

import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select";
import type { Actor, Director, Genre, MovieFiltersState } from "@/types";

export interface MovieFiltersProps {
  filters: MovieFiltersState;
  onChange: (next: MovieFiltersState) => void;
  genres: Genre[];
  directors: Director[];
  actors: Actor[];
  years: number[];
}

export function MovieFilters({
  filters,
  onChange,
  genres,
  directors,
  actors,
  years,
}: MovieFiltersProps) {
  const hasActive =
    filters.search !== "" ||
    filters.genreId !== "" ||
    filters.directorId !== "" ||
    filters.actorId !== "" ||
    filters.releaseYear !== "";

  const update = (patch: Partial<MovieFiltersState>) => {
    onChange({ ...filters, ...patch });
  };

  return (
    <div className="flex flex-col gap-4 rounded-lg border bg-card/50 p-4 md:flex-row md:flex-wrap md:items-end">
      <div className="relative min-w-[200px] flex-1">
        <Search className="absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-muted-foreground" />
        <Input
          placeholder="Search titles or synopsis..."
          className="pl-9"
          value={filters.search}
          onChange={(e) => update({ search: e.target.value })}
        />
      </div>
      <div className="w-full min-w-[160px] md:w-48">
        <label className="mb-1 block text-xs text-muted-foreground">Genre</label>
        <Select
          value={filters.genreId || "all"}
          onValueChange={(v) => update({ genreId: v === "all" ? "" : v })}
        >
          <SelectTrigger>
            <SelectValue placeholder="All genres" />
          </SelectTrigger>
          <SelectContent>
            <SelectItem value="all">All genres</SelectItem>
            {genres.map((g) => (
              <SelectItem key={g.id} value={String(g.id)}>
                {g.name}
              </SelectItem>
            ))}
          </SelectContent>
        </Select>
      </div>
      <div className="w-full min-w-[160px] md:w-48">
        <label className="mb-1 block text-xs text-muted-foreground">Director</label>
        <Select
          value={filters.directorId || "all"}
          onValueChange={(v) => update({ directorId: v === "all" ? "" : v })}
        >
          <SelectTrigger>
            <SelectValue placeholder="All directors" />
          </SelectTrigger>
          <SelectContent>
            <SelectItem value="all">All directors</SelectItem>
            {directors.map((d) => (
              <SelectItem key={d.id} value={String(d.id)}>
                {d.name}
              </SelectItem>
            ))}
          </SelectContent>
        </Select>
      </div>
      <div className="w-full min-w-[140px] md:w-40">
        <label className="mb-1 block text-xs text-muted-foreground">Year</label>
        <Select
          value={filters.releaseYear || "all"}
          onValueChange={(v) => update({ releaseYear: v === "all" ? "" : v })}
        >
          <SelectTrigger>
            <SelectValue placeholder="Any year" />
          </SelectTrigger>
          <SelectContent>
            <SelectItem value="all">Any year</SelectItem>
            {years.map((y) => (
              <SelectItem key={y} value={String(y)}>
                {y}
              </SelectItem>
            ))}
          </SelectContent>
        </Select>
      </div>
      <div className="w-full min-w-[160px] md:w-48">
        <label className="mb-1 block text-xs text-muted-foreground">Actor</label>
        <Select
          value={filters.actorId || "all"}
          onValueChange={(v) => update({ actorId: v === "all" ? "" : v })}
        >
          <SelectTrigger>
            <SelectValue placeholder="All actors" />
          </SelectTrigger>
          <SelectContent>
            <SelectItem value="all">All actors</SelectItem>
            {actors.map((a) => (
              <SelectItem key={a.id} value={String(a.id)}>
                {a.name}
              </SelectItem>
            ))}
          </SelectContent>
        </Select>
      </div>
      {hasActive ? (
        <Button
          type="button"
          variant="outline"
          onClick={() =>
            onChange({
              search: "",
              genreId: "",
              directorId: "",
              actorId: "",
              releaseYear: "",
            })
          }
        >
          Clear filters
        </Button>
      ) : null}
    </div>
  );
}

import { fireEvent, render, screen } from "@testing-library/react";
import { describe, expect, it, vi } from "vitest";

import { MovieFilters } from "@/components/movies/MovieFilters";
import type { MovieFiltersState } from "@/types";

const baseFilters: MovieFiltersState = {
  search: "",
  genreId: "",
  directorId: "",
  actorId: "",
  releaseYear: "",
};

describe("MovieFilters", () => {
  it("renders search and selects", () => {
    const onChange = vi.fn();
    render(
      <MovieFilters
        filters={baseFilters}
        onChange={onChange}
        genres={[{ id: 1, name: "Action", slug: "action" }]}
        directors={[{ id: 2, name: "Dir", bio: null, birth_year: null, photo_url: null }]}
        actors={[{ id: 3, name: "Act", bio: null, birth_year: null, photo_url: null }]}
        years={[2020, 2019]}
      />,
    );

    expect(screen.getByPlaceholderText(/search titles/i)).toBeInTheDocument();
    expect(screen.getByText("Genre")).toBeInTheDocument();
    expect(screen.getByText("Director")).toBeInTheDocument();
    expect(screen.getByText("Year")).toBeInTheDocument();
    expect(screen.getByText("Actor")).toBeInTheDocument();
  });

  it("calls onChange with search text", () => {
    const onChange = vi.fn();
    render(
      <MovieFilters
        filters={baseFilters}
        onChange={onChange}
        genres={[]}
        directors={[]}
        actors={[]}
        years={[]}
      />,
    );

    const input = screen.getByPlaceholderText(/search titles/i);
    fireEvent.change(input, { target: { value: "sci-fi" } });
    expect(onChange).toHaveBeenCalledWith(
      expect.objectContaining({ search: "sci-fi" }),
    );
  });
});

import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { BrowserRouter } from "react-router-dom";
import type { ReactNode } from "react";
import { describe, expect, it } from "vitest";

import { MovieCard } from "@/components/movies/MovieCard";
import type { Movie } from "@/types";

const movie: Movie = {
  id: 42,
  title: "Test Movie Title",
  synopsis: "Synopsis",
  release_year: 2021,
  poster_url: null,
  rating: 8.2,
  runtime_minutes: 118,
  director_id: 1,
  director: {
    id: 1,
    name: "Jane Director",
    bio: null,
    birth_year: 1975,
    photo_url: null,
  },
  genres: [
    { id: 1, name: "Drama", slug: "drama" },
    { id: 2, name: "Thriller", slug: "thriller" },
  ],
  actors: [],
};

function wrapper({ children }: { children: ReactNode }) {
  const client = new QueryClient({
    defaultOptions: { queries: { retry: false } },
  });
  return (
    <QueryClientProvider client={client}>
      <BrowserRouter>{children}</BrowserRouter>
    </QueryClientProvider>
  );
}

describe("MovieCard", () => {
  it("renders title, year, and genres", () => {
    render(<MovieCard movie={movie} />, { wrapper });
    expect(screen.getByText("Test Movie Title")).toBeInTheDocument();
    expect(screen.getByText(/2021/)).toBeInTheDocument();
    expect(screen.getByText("Drama")).toBeInTheDocument();
    expect(screen.getByText("Thriller")).toBeInTheDocument();
  });

  it("heart button toggles localStorage favorites", async () => {
    localStorage.clear();
    const user = userEvent.setup();
    render(<MovieCard movie={movie} />, { wrapper });

    const heart = screen.getByRole("button", {
      name: /add to favorites/i,
    });
    await user.click(heart);
    expect(localStorage.getItem("movie-explorer-favorites")).toBe("[42]");

    await user.click(
      screen.getByRole("button", { name: /remove from favorites/i }),
    );
    expect(localStorage.getItem("movie-explorer-favorites")).toBe("[]");
  });
});

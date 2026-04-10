import { act, renderHook } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";

import { useFavorites } from "@/hooks/useFavorites";

describe("useFavorites", () => {
  afterEach(() => {
    localStorage.clear();
    vi.restoreAllMocks();
  });

  it("adds, removes, toggles, and persists to localStorage", () => {
    const { result } = renderHook(() => useFavorites());

    expect(result.current.favoriteIds).toEqual([]);

    act(() => {
      result.current.addFavorite(5);
    });
    expect(result.current.favoriteIds).toContain(5);
    expect(localStorage.getItem("movie-explorer-favorites")).toBe("[5]");

    act(() => {
      result.current.addFavorite(5);
    });
    expect(result.current.favoriteIds.filter((x) => x === 5).length).toBe(1);

    act(() => {
      result.current.toggleFavorite(7);
    });
    expect(result.current.favoriteIds).toEqual([5, 7]);

    act(() => {
      result.current.toggleFavorite(5);
    });
    expect(result.current.favoriteIds).toEqual([7]);

    act(() => {
      result.current.removeFavorite(7);
    });
    expect(result.current.favoriteIds).toEqual([]);
  });

  it("loads existing ids from localStorage on init", () => {
    localStorage.setItem("movie-explorer-favorites", "[1,2,3]");
    const { result } = renderHook(() => useFavorites());
    expect(result.current.favoriteIds).toEqual([1, 2, 3]);
  });
});

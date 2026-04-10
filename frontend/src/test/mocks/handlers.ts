import { http, HttpResponse } from "msw";

const movie = {
  id: 1,
  title: "Test Movie",
  synopsis: "Synopsis",
  release_year: 2020,
  poster_url: "https://example.com/p.jpg",
  rating: 8.0,
  runtime_minutes: 120,
  director_id: 1,
  director: {
    id: 1,
    name: "Director Name",
    bio: null,
    birth_year: 1970,
    photo_url: null,
  },
  genres: [{ id: 1, name: "Action", slug: "action" }],
  actors: [
    {
      id: 1,
      name: "Actor One",
      bio: null,
      birth_year: 1980,
      photo_url: null,
    },
  ],
};

export const handlers = [
  http.get("http://localhost:8000/api/v1/movies", () => {
    return HttpResponse.json([movie]);
  }),
];

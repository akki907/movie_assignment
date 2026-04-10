export interface Genre {
  id: number;
  name: string;
  slug: string;
}

export interface GenreWithCount extends Genre {
  movie_count: number;
}

export interface Director {
  id: number;
  name: string;
  bio: string | null;
  birth_year: number | null;
  photo_url: string | null;
  movies?: Movie[];
}

export interface Actor {
  id: number;
  name: string;
  bio: string | null;
  birth_year: number | null;
  photo_url: string | null;
  movies?: Movie[];
}

export interface Movie {
  id: number;
  title: string;
  synopsis: string | null;
  release_year: number;
  poster_url: string | null;
  rating: number;
  runtime_minutes: number | null;
  director_id: number;
  director: Director;
  genres: Genre[];
  actors: Actor[];
}

export interface MovieFiltersState {
  search: string;
  genreId: string;
  directorId: string;
  actorId: string;
  releaseYear: string;
}

export interface GenreDetailResponse {
  genre: Genre;
  movie_count: number;
  skip: number;
  limit: number;
  movies: Movie[];
}

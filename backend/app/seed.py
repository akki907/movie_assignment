"""Idempotent database seed with sample movies, actors, directors, and genres."""

from __future__ import annotations

import asyncio
import random
from urllib.parse import quote_plus

from sqlalchemy import func, select

from app.database import AsyncSessionLocal
from app.models import Actor, Director, Genre, Movie

GENRES_DATA: list[tuple[str, str]] = [
    ("Action", "action"),
    ("Drama", "drama"),
    ("Sci-Fi", "sci-fi"),
    ("Thriller", "thriller"),
    ("Comedy", "comedy"),
    ("Horror", "horror"),
    ("Romance", "romance"),
    ("Documentary", "documentary"),
]

DIRECTORS_DATA: list[tuple[str, str, int | None, str | None]] = [
    (
        "Christopher Nolan",
        "Known for intricate narratives and practical effects.",
        1970,
        None,
    ),
    (
        "Greta Gerwig",
        "Writer-director with a distinctive voice for character-driven stories.",
        1983,
        None,
    ),
    (
        "Denis Villeneuve",
        "Visual world-building and atmospheric science fiction.",
        1967,
        None,
    ),
    ("Jordan Peele", "Horror and social commentary with sharp wit.", 1979, None),
    ("Bong Joon-ho", "Genre-blending films with social themes.", 1969, None),
    ("Kathryn Bigelow", "Tense action and grounded realism.", 1951, None),
    ("Wes Anderson", "Symmetrical compositions and whimsical tone.", 1969, None),
    ("Chloé Zhao", "Naturalistic storytelling and landscapes.", 1982, None),
    ("Ryan Coogler", "Character-first blockbusters with cultural depth.", 1986, None),
    ("Alfonso Cuarón", "Long takes and immersive cinematography.", 1961, None),
]

ACTOR_NAMES: list[str] = [
    "Lupita Nyong'o",
    "Timothée Chalamet",
    "Florence Pugh",
    "Oscar Isaac",
    "Zendaya",
    "Michael B. Jordan",
    "Saoirse Ronan",
    "John David Washington",
    "Anya Taylor-Joy",
    "Daniel Kaluuya",
    "Jessica Chastain",
    "Mahershala Ali",
    "Viola Davis",
    "Paul Dano",
    "Elizabeth Olsen",
    "Steven Yeun",
    "Michelle Yeoh",
    "Ke Huy Quan",
    "Cillian Murphy",
    "Emily Blunt",
    "Robert Pattinson",
    "Tilda Swinton",
    "Lakeith Stanfield",
    "Austin Butler",
    "Greta Lee",
    "Colman Domingo",
    "Jodie Comer",
    "Barry Keoghan",
    "Stephanie Hsu",
    "Brian Tyree Henry",
]

MOVIE_TITLES: list[str] = [
    "Echoes of Tomorrow",
    "Midnight in Oslo",
    "The Last Lighthouse",
    "Crimson Horizon",
    "Silent Frequency",
    "Paper Moons Rising",
    "Neon Drift",
    "The Cartographer's Dream",
    "Winter in Marseille",
    "Signal Lost",
    "Golden Hour Express",
    "Fragments of Us",
    "The Quantum Gardener",
    "Rivers Below Zero",
    "Atlas Unbound",
    "Velvet Thunder",
    "The Borrowed Season",
    "Circuits of Grace",
    "Salt and Starlight",
    "The Hollow Choir",
    "Blueprints for Rain",
    "Iron Orchards",
    "Parallel Hearts",
    "The Glass Frontier",
    "Nocturne for Two Cities",
    "Whispers in the Machine",
    "The Ember Archive",
    "Clockwork Tides",
    "Saffron Skies",
    "The Weight of Wings",
]


def _poster_url(title: str) -> str:
    return f"https://placehold.co/300x450?text={quote_plus(title)}"


async def seed() -> None:
    """Insert seed data if the database is empty."""
    async with AsyncSessionLocal() as session:
        existing = await session.scalar(select(func.count()).select_from(Movie))
        if existing and existing > 0:
            return

        random.seed(42)

        genres: list[Genre] = []
        for name, slug in GENRES_DATA:
            g = Genre(name=name, slug=slug)
            session.add(g)
            genres.append(g)
        await session.flush()

        directors: list[Director] = []
        for name, bio, birth_year, photo in DIRECTORS_DATA:
            d = Director(
                name=name,
                bio=bio,
                birth_year=birth_year,
                photo_url=photo,
            )
            session.add(d)
            directors.append(d)
        await session.flush()

        actors: list[Actor] = []
        for i, name in enumerate(ACTOR_NAMES):
            a = Actor(
                name=name,
                bio="Versatile performer with credits across stage and screen.",
                birth_year=1975 + (i % 30),
                photo_url=None,
            )
            session.add(a)
            actors.append(a)
        await session.flush()

        years = list(range(1994, 2025))
        random.shuffle(years)

        for idx, title in enumerate(MOVIE_TITLES):
            year = years[idx % len(years)]
            rating = round(random.uniform(6.5, 9.5), 1)
            runtime = random.choice([92, 98, 105, 112, 118, 124, 132, 141, 150])
            director = directors[idx % len(directors)]
            n_genres = random.randint(2, 4)
            n_actors = random.randint(3, 8)
            picked_genres = random.sample(genres, n_genres)
            picked_actors = random.sample(actors, n_actors)

            synopsis = (
                "When ordinary lives collide with extraordinary circumstances, "
                f"{title} follows characters searching for meaning across "
                "shifting worlds."
            )
            movie = Movie(
                title=title,
                synopsis=synopsis,
                release_year=year,
                poster_url=_poster_url(title),
                rating=rating,
                runtime_minutes=runtime,
                director_id=director.id,
                genres=picked_genres,
                actors=picked_actors,
            )
            session.add(movie)

        await session.commit()


def main() -> None:
    asyncio.run(seed())


if __name__ == "__main__":
    main()

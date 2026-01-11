from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from models import Movie
from dotenv import load_dotenv
import os
from sqlalchemy.ext.asyncio import (
    create_async_engine,
    async_sessionmaker,
    AsyncSession,
)

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_async_engine(DATABASE_URL, future=True)
session_maker = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
session = session_maker()


# BEGIN (write your solution here)
async def get_all_movies(session):
    sql_query = select(Movie).options(selectinload(Movie.director))
    execution_result = await session.execute(sql_query)
    all_movies = execution_result.scalars().all()
    result_list = []
    for film in all_movies:
        filmmaker = film.director.name if film.director else "Без режиссёра"
        film_date = film.release_date.strftime("%Y-%m-%d")
        film_string = (
            f"{film.title} by {filmmaker}, "
            f"released on {film_date}, "
            f"duration: {film.duration} min, "
            f"genre: {film.genre}, "
            f"rating: {film.rating}"
        )
        result_list.append(film_string)
    return result_list
# END

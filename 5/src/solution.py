from sqlalchemy import select, create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, Movie, Director
import os
from dotenv import load_dotenv


load_dotenv()
engine = create_engine(os.environ["DATABASE_URL"])

session = sessionmaker(bind=engine)

Base.metadata.drop_all(engine)
Base.metadata.create_all(engine)


# BEGIN (write your solution here)
def get_movies_with_directors(session):
    query = (
        session.query(
            Movie.title,
            Director.name,
            Movie.release_date,
            Movie.duration,
            Movie.genre,
            Movie.rating
        )
        .join(Director, Movie.director_id == Director.id)
        .order_by(Movie.title)
    )
    formatted_results = []
    for row in query.all():
        formatted_date = row.release_date.strftime('%Y-%m-%d')
        formatted_string = (
            f"{row.title} by {row.name}, "
            f"released on {formatted_date}, "
            f"duration: {row.duration} min, "
            f"genre: {row.genre}, "
            f"rating: {row.rating}"
        )
        formatted_results.append(formatted_string)
    return formatted_results
# END

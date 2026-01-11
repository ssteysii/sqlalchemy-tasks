import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, String, Date, Float
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
import datetime

load_dotenv()
engine = create_engine(os.environ["DATABASE_URL"])


# BEGIN (write your solution here)
class Base(DeclarativeBase):
    pass
class Book(Base):
    __tablename__ = 'books'
    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
        comment="Уникальный идентификатор книги"
    )
    title: Mapped[str] = mapped_column(
        String(256),
        unique=True,
        nullable=False,
        comment="Название книги, должно быть уникальным"
    )
    author: Mapped[str] = mapped_column(
        String(128),
        nullable=False,
        comment="Автор книги"
    )
    published_date: Mapped[datetime.date] = mapped_column(
        Date,
        nullable=False,
        comment="Дата публикации книги"
    )
    pages: Mapped[int] = mapped_column(
        nullable=False,
        comment="Количество страниц в книге"
    )
    genre: Mapped[str] = mapped_column(
        String(64),
        nullable=False,
        comment="Жанр книги"
    )
    rating: Mapped[float] = mapped_column(
        Float,
        nullable=False,
        comment="Рейтинг книги от 0.0 до 10.0"
    )
    def __repr__(self) -> str:
        return (f"<Book(id={self.id}, title='{self.title}', "
                f"author='{self.author}', genre='{self.genre}')>")
    def to_dict(self) -> dict:
        return {
            'id': self.id,
            'title': self.title,
            'author': self.author,
            'published_date': self.published_date.isoformat() 
                if self.published_date else None,
            'pages': self.pages,
            'genre': self.genre,
            'rating': self.rating
        }
# END

Base.metadata.drop_all(engine)
Base.metadata.create_all(engine)

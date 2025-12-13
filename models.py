from pydantic import BaseModel

class MovieCreate(BaseModel):
    title: str
    author: str
    year: int
    genre: str
    rating: float

class Movie(MovieCreate):
    id: int



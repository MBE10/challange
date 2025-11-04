from pydantic import BaseModel

class BookCreate(BaseModel):
    title: str
    author: str
    year: int
    genre: str
    rating: float

class Book(BookCreate):
    id: int


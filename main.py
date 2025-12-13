from fastapi import FastAPI, HTTPException
from typing import List
import database
import models
from models import Book, BookCreate

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "Welcome to Cineverse"}


@app.post("/movies/", response_model=Movie)
def create_movie(movie: MovieCreate):
    """Creates a new movie in the database"""
    movie_id = database.create_movie(movie)
    return models.Movie(id=movie_id, **movie.dict())


@app.get("/movies/{movie_id}", response_model=Movie)
def read_movie(movie_id: int):
    """Reads a single movie from the database"""
    movies = database.read_movies()
    movie = next((m for m in movies if m.id == movie_id), None)
    if movie is None:
        raise HTTPException(status_code=404, detail="Movie not found")
    return movie


@app.put("/books/{book_id}", response_model=Book)
def update_book(book_id: int, book: BookCreate):
    """Updates an existing book"""
    updated = database.update_book(book_id, book)
    if not updated:
        raise HTTPException(status_code=404, detail="Book not found")
    return models.Book(id=book_id, **book.dict())


@app.delete("/books/{book_id}", response_model=dict)
def delete_book(book_id: int):
    """Deletes a book"""
    deleted = database.delete_book(book_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Book not found")
    return {"message": "Book deleted successfully"}

from fastapi import FastAPI, HTTPException
from typing import List
import database
import models
from models import Book, BookCreate

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Welcome to Books CRUD API"}

# ---------------- GET ALL BOOKS ----------------
@app.get("/books/", response_model=List[Book])
def read_all_books():
    """Retrieve all books from the database"""
    books = database.read_books()
    return books

# ---------------- GET SINGLE BOOK ----------------
@app.get("/books/{book_id}", response_model=Book)
def read_book(book_id: int):
    """Retrieve a single book by ID"""
    books = database.read_books()
    book = next((b for b in books if b.id == book_id), None)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

# ---------------- CREATE BOOK ----------------
@app.post("/books/", response_model=Book)
def create_book(book: BookCreate):
    """Create a new book in the database"""
    book_id = database.create_book(book)
    return models.Book(id=book_id, **book.dict())

# ---------------- UPDATE BOOK ----------------
@app.put("/books/{book_id}", response_model=Book)
def update_book(book_id: int, book: BookCreate):
    """Update an existing book"""
    updated = database.update_book(book_id, book)
    if not updated:
        raise HTTPException(status_code=404, detail="Book not found")
    return models.Book(id=book_id, **book.dict())

# ---------------- DELETE BOOK ----------------
@app.delete("/books/{book_id}", response_model=dict)
def delete_book(book_id: int):
    """Delete a book by ID"""
    deleted = database.delete_book(book_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Book not found")
    return {"message": "Book deleted successfully"}




import sqlite3
from models import Book, BookCreate


def create_connection():
    connection = sqlite3.connect("books.db")
    connection.row_factory = sqlite3.Row
    return connection


def create_table():
    connection = create_connection()
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            year INTEGER NOT NULL,
            genre TEXT NOT NULL,
            rating REAL NOT NULL
        )
    """)
    connection.commit()
    connection.close()


create_table()


def create_book(book: BookCreate) -> int:
    connection = create_connection()
    cursor = connection.cursor()
    cursor.execute(
        "INSERT INTO books (title, author, year, genre, rating) VALUES (?, ?, ?, ?, ?)",
        (book.title, book.author, book.year, book.genre, book.rating)
    )
    connection.commit()
    book_id = cursor.lastrowid
    connection.close()
    return book_id



def read_books():
    connection = create_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM books")
    rows = cursor.fetchall()
    connection.close()
    books = [
        Book(
            id=row["id"],
            title=row["title"],
            author=row["author"],
            year=row["year"],
            genre=row["genre"],
            rating=row["rating"]
        )
        for row in rows
    ]
    return books


def update_book(book_id: int, book: BookCreate) -> bool:
    connection = create_connection()
    cursor = connection.cursor()
    cursor.execute(
        "UPDATE books SET title=?, author=?, year=?, genre=?, rating=? WHERE id=?",
        (book.title, book.author, book.year, book.genre, book.rating, book_id)
    )
    connection.commit()
    updated = cursor.rowcount
    connection.close()
    return updated > 0



def delete_book(book_id: int) -> bool:
    connection = create_connection()
    cursor = connection.cursor()
    cursor.execute("DELETE FROM books WHERE id = ?", (book_id,))
    connection.commit()
    deleted = cursor.rowcount
    connection.close()
    return deleted > 0

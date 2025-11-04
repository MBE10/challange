import sqlite3
from models import Book, BookCreate


def create_connection():
    """Creates a connection to the SQLite database."""
    connection = sqlite3.connect("books.db")
    connection.row_factory = sqlite3.Row
    return connection


def create_table():
    """Creates the books table in the database if it doesn't exist."""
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
    """
    Adds a new book to the database.

    Args:
        book (BookCreate): A pydantic model containing the details of the book to be created.

    Returns:
        int: The ID of the newly created book in the database.
    """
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
    """
    Retrieves all books from the database.

    Returns:
        list: A list of Book models representing all books in the database.
    """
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
    """
    Updates an existing book in the database.

    Args:
        book_id (int): The ID of the book to update.
        book (BookCreate): A pydantic model containing the new details of the book.

    Returns:
        bool: True if the book was updated successfully, False otherwise.
    """
    connection = create_connection()
    cursor = connection.cursor()
    cursor.execute(
        "UPDATE books SET title = ?, author = ?, year = ?, genre = ?, rating = ? WHERE id = ?",
        (book.title, book.author, book.year, book.genre, book.rating, book_id)
    )
    connection.commit()
    updated = cursor.rowcount
    connection.close()
    return updated > 0


def delete_book(book_id: int) -> bool:
    """
    Deletes a book from the database by its ID.

    Args:
        book_id (int): The ID of the book to delete.

    Returns:
        bool: True if the book was deleted successfully, False otherwise.
    """
    connection = create_connection()
    cursor = connection.cursor()
    cursor.execute("DELETE FROM books WHERE id = ?", (book_id,))
    connection.commit()
    deleted = cursor.rowcount
    connection.close()
    return deleted > 0

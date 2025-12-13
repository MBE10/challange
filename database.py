import sqlite3
from models import Book, BookCreate

DB_FILE = "movies.db"

def create_connection():
    connection = sqlite3.connect("DB_FILE")
    connection.row_factory = sqlite3.Row
    return connection


def create_table():
    connection = create_connection()
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS movies (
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


def create_movie(movie: MovieCreate) -> int:
    connection = create_connection()
    cursor = connection.cursor()
    cursor.execute(
        "INSERT INTO movies (title, author, year, genre, rating) VALUES (?, ?, ?, ?, ?)",
        (movie.title, movie.author, movie.year, movie.genre, movie.rating)
    )
    connection.commit()
    movie_id = cursor.lastrowid
    connection.close()
    return movie_id



def read_movies():
    connection = create_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM movies")
    rows = cursor.fetchall()
    connection.close()
    movies = [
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
    return movies


def update_movie(movie_id: int, movie: MovieCreate) -> bool:
    connection = create_connection()
    cursor = connection.cursor()
    cursor.execute(
        "UPDATE movies SET title=?, author=?, year=?, genre=?, rating=? WHERE id=?",
        (movie.title, movie.author, movie.year, movie.genre, movie.rating, movie_id)
    )
    connection.commit()
    updated = cursor.rowcount
    connection.close()
    return updated > 0



def delete_movie(movie_id: int) -> bool:
    connection = create_connection()
    cursor = connection.cursor()
    cursor.execute("DELETE FROM movies WHERE id = ?", (movie_id,))
    connection.commit()
    deleted = cursor.rowcount
    connection.close()
    return deleted > 0

import sqlite3

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel


DATABASE_NAME = "library.db"

app = FastAPI()


class Book(BaseModel):
    title: str
    author: str
    year: int


def get_connection():
    return sqlite3.connect(DATABASE_NAME)


def create_table():
    # TODO: Connect to the database and create the books table.
    pass


# TODO: Call create_table() when the application starts.


@app.get("/books")
def get_books():
    # TODO: Read all books from the database and return them.
    pass


@app.post("/books", status_code=status.HTTP_201_CREATED)
def create_book(book: Book):
    # TODO: Insert the book and return the newly created record.
    pass


@app.get("/books/{book_id}")
def get_book(book_id: int):
    # TODO: Retrieve one book or raise a 404 HTTPException.
    pass


@app.put("/books/{book_id}")
def update_book(book_id: int, book: Book):
    # TODO: Update one book or raise a 404 HTTPException.
    pass


@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    # TODO: Delete one book or raise a 404 HTTPException.
    pass

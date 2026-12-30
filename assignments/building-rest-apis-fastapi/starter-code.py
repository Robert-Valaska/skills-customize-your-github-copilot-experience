from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel


app = FastAPI()

books = []


class Book(BaseModel):
    title: str
    author: str
    year: int


@app.get("/")
def read_root():
    # TODO: Return a welcome message
    pass


# TODO: Implement GET /books
# TODO: Implement POST /books
# TODO: Implement GET /books/{book_id}
# TODO: Implement PUT /books/{book_id}

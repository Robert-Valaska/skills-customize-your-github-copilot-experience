# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Learn to build and test a REST API using FastAPI. Practice creating API routes, handling HTTP methods and status codes, and validating request data.

## 📝 Tasks

### 🛠️ Create the API and Book Model

#### Description
Set up a FastAPI application and define a Pydantic model that represents a book in an in-memory library.

#### Requirements
Completed program should:

- Create a FastAPI application named `app`
- Define a `Book` model with `title`, `author`, and `year` fields
- Return a welcome message from a `GET /` route
- Use an in-memory list to store books

### 🛠️ Add Book Routes

#### Description
Implement routes that allow a client to list books and add a new book.

#### Requirements
Completed program should:

- Return all books from `GET /books`
- Accept book data on `POST /books`
- Add a valid book to the in-memory list
- Return the created book with a success status code

### 🛠️ Retrieve and Update Books

#### Description
Complete the API with routes for retrieving and updating a single book by its ID.

#### Requirements
Completed program should:

- Return one book from `GET /books/{book_id}`
- Return a 404 response when the requested book does not exist
- Update an existing book from `PUT /books/{book_id}`
- Return the updated book or a 404 response

### 🛠️ Document and Test the API

#### Description
Use FastAPI's automatic documentation and test the API endpoints with an HTTP client or the interactive docs.

#### Requirements
Completed program should:

- Run successfully with `uvicorn main:app --reload`
- Expose interactive documentation at `/docs`
- Demonstrate successful GET, POST, and PUT requests
- Demonstrate a 404 response for an unknown book ID

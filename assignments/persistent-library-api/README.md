# 📘 Assignment: Persistent Library API

## 🎯 Objective

Build a FastAPI library API that stores and retrieves books in a SQLite database. Practice database connections, SQL queries, CRUD operations, and HTTP status codes.

## 📝 Tasks

### 🛠️ Create the SQLite Database

#### Description
Set up a SQLite database and create a `books` table for storing library records. The starter code includes a helper function that opens a database connection.

#### Requirements
Completed program should:

- Create a `library.db` SQLite database if it does not already exist
- Create a `books` table with `id`, `title`, `author`, and `year` columns
- Run the table setup before the API starts


### 🛠️ Implement Create and Read Routes

#### Description
Use SQL queries to add books to the database and retrieve stored records through FastAPI routes.

#### Requirements
Completed program should:

- Return all books from `GET /books`
- Insert a validated book into the database from `POST /books`
- Return the newly created book with a `201` status code
- Return one book from `GET /books/{book_id}`
- Return a `404` response when the requested book does not exist


### 🛠️ Implement Update and Delete Routes

#### Description
Complete the remaining CRUD operations using the book ID to update or remove database records.

#### Requirements
Completed program should:

- Update an existing book with `PUT /books/{book_id}`
- Return `404` when the update target does not exist
- Delete an existing book with `DELETE /books/{book_id}`
- Return `404` when the delete target does not exist
- Return a success status and a clear response message after deletion


### 🛠️ Test Data Persistence

#### Description
Run the API and test the routes with an HTTP client or FastAPI's interactive documentation.

#### Requirements
Completed program should:

- Continue to show previously added books after the API server restarts
- Use parameterized SQL queries so user input is safely handled
- Test at least one create, one read, one update, and one delete operation

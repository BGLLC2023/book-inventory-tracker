# Book Inventory Tracker API

FastAPI backend for managing book inventory with SQLAlchemy database.

## Features
- CRUD operations for books
- SQLAlchemy ORM with SQLite
- Pydantic data validation
- RESTful API design

## Tech Stack
- FastAPI
- SQLAlchemy
- Pydantic
- SQLite

## Setup
```bash
pip install -r requirements.txt
python main.py
```

## Endpoints
POST	/add-book	Creates a new book record in the database.	201 Created
GET	/books	Retrieves a full list of all books in the inventory.	200 OK
GET	/get-book/{id}	Fetches detailed information for a single book by its ID.	200 OK
PUT	/update-book/{id}	Updates specific fields of an existing book (partial update supported).	200 OK
DELETE	/delete-book/{id}	Permanently removes a book from the system.	204 No Content

# Task 10 – FastAPI Relationships: To-Do Management API

## Project Overview

Developed a simple To-Do Management API using FastAPI and SQLAlchemy to understand database relationships and CRUD operations.

The project establishes a one-to-many relationship between Users and Tasks, allowing one user to manage multiple tasks.

## Technologies Used

- Python
- FastAPI
- SQLAlchemy ORM
- SQLite
- Pydantic
- Swagger UI

## Project Structure

```text
task 10/
├── app/
│   ├── models/
│   │   ├── user.py
│   │   └── task.py
│   ├── schemas/
│   │   ├── user.py
│   │   └── task.py
│   ├── routers/
│   │   ├── user.py
│   │   └── task.py
│   ├── database.py
│   └── main.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Features

- Create and retrieve users.
- Create, retrieve, update, and delete tasks.
- Establish a one-to-many relationship between users and tasks.
- Retrieve all tasks associated with a particular user.
- Retrieve the user associated with a particular task.
- Handle invalid user and task IDs.

## API Endpoints

### Users

| Method | Endpoint | Description |
|---|---|---|
| POST | `/users/` | Create a user |
| GET | `/users/` | Retrieve all users |
| GET | `/users/{user_id}/tasks` | Retrieve a user's tasks |

### Tasks

| Method | Endpoint | Description |
|---|---|---|
| POST | `/tasks/` | Create a task |
| GET | `/tasks/` | Retrieve all tasks |
| GET | `/tasks/{task_id}` | Retrieve a task |
| PUT | `/tasks/{task_id}` | Update a task |
| DELETE | `/tasks/{task_id}` | Delete a task |
| GET | `/tasks/{task_id}/user` | Retrieve the task's user |

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the FastAPI server:

```bash
python -m uvicorn app.main:app --reload
```

Open Swagger UI:

```text
http://127.0.0.1:8000/docs
```

## Learning Outcomes

- Understanding SQLAlchemy ORM relationships.
- Implementing one-to-many relationships.
- Working with foreign keys and relationship attributes.
- Organizing FastAPI applications using routers, models, and schemas.
- Implementing and testing CRUD operations.

**Status:** Completed
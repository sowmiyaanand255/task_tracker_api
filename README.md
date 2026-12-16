# Task Tracker API

A RESTful Task Tracker API built using Python and Flask. It allows users to register, log in, and manage their personal tasks securely.

## Features

- User registration and login
- JWT-based authentication
- Create a task
- View all tasks
- View a single task
- Update a task
- Delete a task
- Filter tasks by status and priority
- Pagination
- Swagger UI API documentation
- Automated tests using pytest

## Technologies Used

- Python
- Flask
- SQLite
- JWT Authentication
- Swagger UI
- Pytest

## Installation and Setup

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Start the Flask application:

```bash
python run.py
```

The application will run at `http://127.0.0.1:5000`.

## API Endpoints

### Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | `/auth/register` | Register a user |
| POST | `/auth/login` | Log in a user |

### Tasks

| Method | Endpoint | Description |
|---|---|---|
| POST | `/tasks` | Create a task |
| GET | `/tasks` | Get all tasks |
| GET | `/tasks/{task_id}` | Get a specific task |
| PATCH | `/tasks/{task_id}` | Update a task |
| DELETE | `/tasks/{task_id}` | Delete a task |

Task endpoints require a valid JWT access token.

### Filtering and Pagination

The GET `/tasks` endpoint supports:

- `status`: Filter tasks by status.
- `priority`: Filter tasks by priority.
- `page`: Select the page number.
- `limit`: Set the number of tasks per page.

Example:

```text
/tasks?status=pending&priority=high&page=1&limit=10
```

## Swagger Documentation

Open the following URL after starting the Flask application:

`http://127.0.0.1:5000/swagger`

## Running Tests

Run the following command in the terminal:

```bash
pytest
```

## Security Note

Use a strong, randomly generated secret key for production. Do not commit real secret keys or access tokens to the repository.
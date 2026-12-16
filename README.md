# Task Tracker API

A RESTful Task Tracker API built using Python, Flask, and SQLite. It allows users to register, log in, and securely manage their personal tasks using JWT authentication.

## Features

- User registration and login
- JWT-based authentication
- Password hashing
- Create, view, update, and delete tasks
- Filter tasks by status and priority
- Pagination
- User-specific task access
- Input validation
- Swagger UI API documentation
- Automated tests using pytest

## Technologies Used

- Python 3.10+
- Flask
- SQLite
- JWT Authentication
- Swagger UI
- Pytest

## Project Structure

```text
task_tracker_api/
│
├── app/
│   ├── __init__.py
│   ├── auth.py
│   ├── database.py
│   │
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── auth_routes.py
│   │   └── task_routes.py
│   │
│   └── static/
│       └── swagger.json
│
├── tests/
│   ├── test_auth.py
│   └── test_tasks.py
│
├── .gitignore
├── requirements.txt
├── run.py
├── README.md
└── task_tracker.db (generated locally)
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/sowmiyaanand255/task_tracker_api.git
```

2. Navigate to the project directory:

```bash
cd task_tracker_api
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment:

Windows:

```bash
venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Configure a secret key using an environment variable before starting the application.

Windows PowerShell:

```powershell
$env:SECRET_KEY="your-random-secret-key"
```

## Running the Application

Start the Flask application:

```bash
python run.py
```

The API will be available at:

```text
http://127.0.0.1:5000
```

## Swagger API Documentation

Open the following URL in your browser:

```text
http://127.0.0.1:5000/swagger
```

Swagger UI allows you to explore and test the API endpoints.

## API Endpoints

### Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | `/auth/register` | Register a new user |
| POST | `/auth/login` | Log in a user |

### Task Management

| Method | Endpoint | Description |
|---|---|---|
| POST | `/tasks` | Create a task |
| GET | `/tasks` | Get all tasks |
| GET | `/tasks/{task_id}` | Get a specific task |
| PATCH | `/tasks/{task_id}` | Update a task |
| DELETE | `/tasks/{task_id}` | Delete a task |

All task endpoints require a valid JWT access token.

## Sample API Requests

### 1. Register a User

```bash
curl -X POST http://127.0.0.1:5000/auth/register \
-H "Content-Type: application/json" \
-d '{"name":"John","email":"john@example.com","password":"python123"}'
```

### 2. Login

```bash
curl -X POST http://127.0.0.1:5000/auth/login \
-H "Content-Type: application/json" \
-d '{"email":"john@example.com","password":"python123"}'
```

Copy the access token returned by the login endpoint.

### 3. Create a Task

Replace `YOUR_ACCESS_TOKEN` with your actual login token.

```bash
curl -X POST http://127.0.0.1:5000/tasks \
-H "Content-Type: application/json" \
-H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
-d '{"title":"Complete backend assignment","description":"Finish Task Tracker API","status":"pending","priority":"high"}'
```

### 4. Get All Tasks

```bash
curl -X GET "http://127.0.0.1:5000/tasks?page=1&limit=10" \
-H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### 5. Update a Task

```bash
curl -X PATCH http://127.0.0.1:5000/tasks/1 \
-H "Content-Type: application/json" \
-H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
-d '{"title":"Updated task","status":"in_progress"}'
```

### 6. Delete a Task

```bash
curl -X DELETE http://127.0.0.1:5000/tasks/1 \
-H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

## Running Tests

Run all automated tests from the project root:

```bash
pytest
```

The tests use an isolated temporary SQLite database.

## Security

- Passwords are stored as hashes.
- Task endpoints require JWT authentication.
- Users can access only their own tasks.
- Secret keys and database files should not be committed to GitHub.
- Use a strong, randomly generated secret key in production.

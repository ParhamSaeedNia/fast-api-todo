# FastAPI Todo App

A simple todo application built with FastAPI, featuring authentication with httpOnly cookies and best practices.

## Features

- ✅ User authentication (register/login) with JWT tokens
- ✅ httpOnly cookie-based authentication (secure and XSS-resistant)
- ✅ CRUD operations for todos
- ✅ User-specific todos (each user only sees their own todos)
- ✅ Password hashing with bcrypt
- ✅ SQLAlchemy ORM with SQLite database
- ✅ Pydantic schemas for request/response validation
- ✅ Proper error handling
- ✅ CORS middleware configured
- ✅ Interactive API documentation at `/docs`

## Project Structure

```
.
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI app initialization
│   ├── config.py            # Configuration settings
│   ├── database.py          # Database setup
│   ├── models.py            # SQLAlchemy models
│   ├── schemas.py           # Pydantic schemas
│   ├── auth.py              # Authentication utilities
│   ├── dependencies.py      # Common dependencies
│   └── routers/
│       ├── __init__.py
│       ├── auth.py          # Authentication routes
│       └── todos.py         # Todo routes
├── main.py                  # Entry point
├── requirements.txt         # Dependencies
└── README.md
```

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. (Optional) Create a `.env` file for configuration:
```env
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///./todos.db
ACCESS_TOKEN_EXIRE_MINUTES=30
```

## Running the Application

Start the server:
```bash
uvicorn main:app --reload
```

Or if you prefer to run from the app directory:
```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

Interactive API documentation:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## API Endpoints

### Authentication

- `POST /auth/register` - Register a new user
  - Body: `{"username": "string", "email": "string", "password": "string"}`
  
- `POST /auth/login` - Login and receive httpOnly cookie
  - Body: `{"username": "string", "password": "string"}`
  - Sets `access_token` as httpOnly cookie
  
- `POST /auth/logout` - Logout (clears cookie)

### Todos

All todo endpoints require authentication (httpOnly cookie must be set).

- `GET /todos` - Get all todos for the current user
  - Query params: `skip` (default: 0), `limit` (default: 100)
  
- `GET /todos/{todo_id}` - Get a specific todo
  
- `POST /todos` - Create a new todo
  - Body: `{"title": "string", "description": "string (optional)"}`
  
- `PUT /todos/{todo_id}` - Update a todo
  - Body: `{"title": "string (optional)", "description": "string (optional)", "is_completed": "boolean (optional)"}`
  
- `DELETE /todos/{todo_id}` - Delete a todo

## Security Features

- **httpOnly Cookies**: Tokens stored in httpOnly cookies prevent XSS attacks
- **Password Hashing**: Passwords are hashed using bcrypt
- **JWT Tokens**: Secure token-based authentication
- **User Isolation**: Users can only access their own todos
- **CORS Protection**: CORS middleware configured for cross-origin requests

## Testing with curl

### Register a user:
```bash
curl -X POST "http://localhost:8000/auth/register" \
  -H "Content-Type: application/json" \
  -d '{"username": "testuser", "email": "test@example.com", "password": "testpass123"}'
```

### Login (saves cookie automatically):
```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"username": "testuser", "password": "testpass123"}' \
  -c cookies.txt
```

### Create a todo:
```bash
curl -X POST "http://localhost:8000/todos" \
  -H "Content-Type: application/json" \
  -d '{"title": "My first todo", "description": "This is a test todo"}' \
  -b cookies.txt
```

### Get all todos:
```bash
curl -X GET "http://localhost:8000/todos" \
  -b cookies.txt
```

## Best Practices Implemented

- ✅ Separation of concerns (routers, models, schemas, dependencies)
- ✅ Dependency injection for database sessions
- ✅ Pydantic schemas for request/response validation
- ✅ Proper error handling with HTTP exceptions
- ✅ Password hashing (never store plain text)
- ✅ httpOnly cookies for token storage
- ✅ User authentication and authorization
- ✅ Database relationships properly defined
- ✅ Type hints throughout
- ✅ Environment variable support for configuration

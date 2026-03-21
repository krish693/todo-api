# Todo REST API

A simple REST API built with **FastAPI** and **Python** that supports full CRUD operations.

## 🚀 Tech Stack
- **FastAPI** - Python web framework
- **Uvicorn** - ASGI server
- **Pydantic** - Data validation

## ⚙️ Setup & Installation

1. Clone the repository
   git clone https://github.com/YOURNAME/todo-api.git
   cd todo-api

2. Create virtual environment
   python -m venv venv
   venv\Scripts\activate

3. Install dependencies
   pip install fastapi uvicorn

4. Run the server
   uvicorn main:app --reload

5. Open in browser
   http://127.0.0.1:8000/docs

## 📌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Health check |
| GET | /todos | Get all todos |
| POST | /todos | Create a new todo |
| GET | /todos/{id} | Get a single todo |
| PUT | /todos/{id} | Update a todo |
| DELETE | /todos/{id} | Delete a todo |

## 📝 Exa
# 🚀 Todo REST API | FastAPI

<p align="center">
  <b>A lightweight RESTful API for managing tasks, built with Python and FastAPI.</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/FastAPI-Framework-009688?logo=fastapi&logoColor=white" />
  <img src="https://img.shields.io/badge/Uvicorn-ASGI%20Server-green" />
  <img src="https://img.shields.io/badge/API-REST-orange" />
  <img src="https://img.shields.io/badge/Status-Active-success" />
</p>

---

## 📌 About the Project

**Todo REST API** is a backend application developed using **Python and FastAPI** that provides a set of RESTful endpoints to manage everyday tasks.

The application supports complete CRUD (Create, Read, Update, Delete) functionality, allowing users to create tasks, retrieve existing tasks, update their details, and delete them through HTTP requests.

It uses FastAPI for building API endpoints and Pydantic for request data validation.

This project demonstrates fundamental backend development concepts, REST API architecture, HTTP methods, and API testing.

## ✨ Features

- ➕ **Create Tasks:** Add new tasks with a title and description.
- 📋 **Retrieve All Tasks:** Fetch the complete list of tasks.
- 🔍 **Retrieve Single Task:** Get task details using its unique ID.
- ✏️ **Update Tasks:** Modify task information and completion status.
- 🗑️ **Delete Tasks:** Remove tasks using their unique IDs.
- ✅ **Task Completion:** Track whether a task is completed or pending.
- 🛡️ **Data Validation:** Validate incoming request data using Pydantic.
- ⚡ **Interactive API Documentation:** Explore and test endpoints using Swagger UI.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| FastAPI | REST API development |
| Uvicorn | ASGI server |
| Pydantic | Request validation |

## 📂 Project Structure

```text
todo-api/
│
├── main.py          # Main application and API endpoints
├── README.md        # Project documentation
└── .gitignore       # Git ignored files
```

## ⚙️ Installation & Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/krish693/todo-api.git
```

### 2. Navigate to the Project Directory

```bash
cd todo-api
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows (PowerShell):**
```powershell
venv\Scripts\Activate
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install fastapi uvicorn
```

### 5. Start the Development Server

```bash
uvicorn main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

## 📡 API Endpoints

The following endpoints are available:

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API status |
| POST | `/todos` | Create a new task |
| GET | `/todos` | Retrieve all tasks |
| GET | `/todos/{todo_id}` | Retrieve a specific task |
| PUT | `/todos/{todo_id}` | Update an existing task |
| DELETE | `/todos/{todo_id}` | Delete a task |

## 🧪 API Usage Examples

### 1. Create a Task

**POST** `/todos`

Request Body:

```json
{
  "title": "Learn FastAPI",
  "description": "Understand REST API development",
  "completed": false
}
```

### 2. Get All Tasks

**GET** `/todos`

Returns all available tasks.

### 3. Get a Specific Task

**GET** `/todos/1`

Retrieves the task with ID `1`.

### 4. Update a Task

**PUT** `/todos/1`

Request Body:

```json
{
  "title": "Master FastAPI",
  "description": "Build backend applications",
  "completed": true
}
```

### 5. Delete a Task

**DELETE** `/todos/1`

Deletes the task with ID `1`.

## 📖 Interactive API Documentation

FastAPI automatically generates interactive API documentation.

After starting the server, visit:

**Swagger UI:**
http://127.0.0.1:8000/docs

**ReDoc:**
http://127.0.0.1:8000/redoc

You can explore all available endpoints, provide request data, and test API operations directly from your browser.

## ⚠️ Current Implementation Notes

- Tasks are currently stored in an in-memory Python list.
- Data is not permanently stored in a database.
- All tasks are lost when the application restarts.
- The application is intended as a learning project and a foundation for further backend development.

## 🔮 Future Improvements

- Integrate PostgreSQL or MySQL for persistent storage.
- Implement user authentication and authorization.
- Add task filtering and searching.
- Introduce pagination for task retrieval.
- Add automated unit and integration tests.
- Deploy the API to a cloud platform.

## 🎯 Learning Outcomes

Through this project, I explored:

- RESTful API architecture.
- HTTP methods and status codes.
- CRUD operations.
- FastAPI application development.
- Pydantic data validation.
- Dynamic URL path parameters.
- Running Python applications using Uvicorn.
- Interactive API testing with Swagger UI.

## 👨‍💻 Author

**Krish Rauniyar**

Computer Science Student | Full Stack Developer | Problem Solver

- GitHub: [@krish693](https://github.com/krish693)
- Portfolio: [Visit My Portfolio](https://portfolio-taupe-six-o3cb19m7tj.vercel.app/)

---

<p align="center">
  ⭐ If you find this project interesting, consider giving it a star!
</p>

<p align="center">
  <b>Built with ❤️ using Python and FastAPI</b>
</p>

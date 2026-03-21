
from fastapi import FastAPI,HTTPException
from pydantic import BaseModel

app = FastAPI()

# Fake database — just a list in memory
todos=[]
counter=1 # to give each todo a unique ID

class Todo(BaseModel):
    title: str
    description: str
    completed: bool = False  # default is False

@app.get("/")
def home():
    return {"message": "Todo API is done running"}

@app.post("/todos")
def create_todo(todo: Todo):
    global counter
    new_todo = {
        "id": counter,
        "title": todo.title,
        "description": todo.description,
        "completed": todo.completed
    }
    todos.append(new_todo)
    counter += 1
    return new_todo

@app.get("/todos")
def get_todos():
    return todos

@app.get("/todos/{todo_id}")
def get_todo(todo_id: int):
    for todo in todos:
        if todo["id"] == todo_id:
            return todo
    raise HTTPException(status_code=404, detail="Todo not found")

@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, updated: Todo):
    for todo in todos:
        if todo["id"] == todo_id:
            todo["title"] = updated.title
            todo["description"] = updated.description
            todo["completed"] = updated.completed
            return todo
    raise HTTPException(status_code=404, detail="Todo not found")


@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    for index, todo in enumerate(todos):
        if todo["id"] == todo_id:
            todos.pop(index)
            return {"message": "Todo deleted successfully"}
    raise HTTPException(status_code=404, detail="Todo not found")
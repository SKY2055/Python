# Define Data Model using Pydantic 
# Use Pydantic to define the structure for a "Todo" item. This provides automatic data validation and clear documentation for your API. 
import uvicorn
from typing import List, Optional
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

# Create a FastAPI instance
app = FastAPI()

# Pydantic model for a Todo item



class TodoItem(BaseModel):
    id: int
    name: str = Field(min_length=1, max_length=100, description="The name of the todo item")
    is_completed: str = 'Pending'

# In-memory "database" (a simple list for beginners)
todos_db: List[TodoItem] = []

# Implement API Endpoints (CRUD Operations) 
# Add the basic Create, Read, Update, and Delete operations using FastAPI's decorators. 

# Create a new Todo (POST):
@app.post("/todos/", response_model=TodoItem)
def create_todo(item: TodoItem):
    todos_db.append(item)
    return item

# Read all Todos (GET):
@app.get("/todos/", response_model=List[TodoItem])
def read_todos():
    return todos_db

# Read a specific Todo by ID (GET):
@app.get("/todos/{item_id}", response_model=TodoItem)
def read_todo(item_id: int):
    for item in todos_db:
        if item.id == item_id:
            return item
    raise HTTPException(status_code=404, detail="Item not found")

# Update a Todo (PUT):
@app.put("/todos/{item_id}", response_model=TodoItem)
def update_todo(item_id: int, item_update: TodoItem):
    for index, item in enumerate(todos_db):
        if item.id == item_id:
            if item_update.is_completed =="completed":
                print("DEBUG")
                todos_db[index] = item_update
                
                return item_update
            
            raise HTTPException(status_code=404, detail="Either completed or Pending input in status field.")
        raise HTTPException(status_code=404, detail="Item not found")

# Delete a Todo (DELETE):
@app.delete("/todos/{item_id}")
def delete_todo(item_id: int):
    for index, item in enumerate(todos_db):
        if item.id == item_id:
            del todos_db[index]
            return {"message": "Item deleted"}
    raise HTTPException(status_code=404, detail="Item not found")





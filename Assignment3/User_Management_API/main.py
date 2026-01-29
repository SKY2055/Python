#Project 1: User Management API (CRUD)
'''
Objective

Create a REST API to manage users in an application.

--Student Tasks / Commands

Create a FastAPI project named user_management_api

Implement an API to register a new user

Implement an API to view all users

Implement an API to view a user by ID

Implement an API to update user details

Implement an API to delete a user

Validate user input (ID, name, email)

Return proper success and error responses

Test all APIs using Swagger UI

--Functional Requirements

Each user must have:

User ID

Name

Email

User ID must be unique

Return an error if the user is not found

-- HTTP Methods to Use

POST → Create user

GET → Retrieve users

PUT → Update user

DELETE → Remove user
'''

from fastapi import FastAPI, HTTPException, Form
from models import User
from fastapi.responses import HTMLResponse

app = FastAPI(title = "User Management API")

@app.get("/")
def read_root():
    return {"message": "Welcome to User Management API.!"}

users_db = []

@app.get("/users")
def get_user():
    return {"users":users_db} 

@app.post("/users")
def create_user(user: User):

    for existing_user in users_db:
        if existing_user.id == user.id:
            raise HTTPException(status_code=400, detail="User ID already exists")
            
    users_db.append(user)
                
        
    return {"message": "User created successfully", "data": user}

@app.get("/get", response_class=HTMLResponse)
def user_form():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Create User</title>
    </head>
    <body>
        <h2>Create User</h2>
        <form method="post" action="/users">
            <label>ID:</label><br>
            <input type="number" name="id" placeholder="10060" required><br><br>

            <label>Name:</label><br>
            <input type="text" name="name" placeholder="John Doe" required><br><br>

            <label>Email:</label><br>
            <input type="email" name="email" required><br><br>

            <button type="submit">Create User</button>
        </form>
    </body>
    </html>
    """

@app.put("/users")
def update_user(user_id:int, updated_data: User):
    
    user_to_update = None
    
    for existing_users in users_db:
        if existing_users.id == user_id:
            user_to_update = existing_users
            
    if not user_to_update:
        raise HTTPException(status_code=404, detail=f"User with ID {user_id} not found.")
    
    user_to_update.name = updated_data.name
    user_to_update.email = updated_data.email
    return {f"{user_to_update} updated successfully."}

@app.delete("/users/{user_id}")
def delete_user(user_id:int):
    user_to_delete = None
    
    for existing_users in users_db:
        if existing_users.id == user_id:
            user_to_delete = existing_users
            break
            
    if not user_to_delete:
        raise HTTPException(status_code=404, detail=f"User with ID {user_id} not found.")
    
    users_db.remove(user_to_delete)
    return {f"{user_to_delete} deleted successfully."}
            

    

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8002)
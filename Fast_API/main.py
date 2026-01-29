import uvicorn
import nest_asyncio
from fastapi import FastAPI

import requests

# 1. Create the App instance
app = FastAPI()

# 2. Define a Path Operation (Route)
@app.get("/")
def root():
    return {"message": "Hello World, welcome to FastAPI!"}



@app.get("/api_url")
def api_url():
    api_url = "https://jsonplaceholder.typicode.com/todos/1"

    # Make the GET request
    response = requests.get(api_url)
    print(response)
    # The response object contains all the information
    print(f"Status Code: {response.status_code}") # 200 means OK

    # The actual data is in the response body
    # .text gives the raw text, .json() parses it directly into a Python dict
    if response.status_code == 200:
        data = response.json()
        print("Data from API:")
        print(data)
        print(f"Title: {data['title']}")
    else:
        data = []
        print(f"Failed to fetch data. Status code: {response.status_code}")
    
    return {"data":data}

@app.post("/add")
def add(a:int,b:int):
    
    return {"add":a + b, "sub":a - b, "mul": a * b, "div": a / b} 

@app.post("/email_checker")
def email(user: str):
    if "@" in user and ".com" in user:
        valid_email=f"Valid Email: {user}"
    else:
        valid_email= "Invalid format."
        
    return {"Result":valid_email, "email":user}

@app.post("/discount_calculator")
def apply_discount(original_price:int, discount_percent:int):
    saved_amount = original_price * (discount_percent / 100)
    final_price = original_price - saved_amount
    
    return {"Final Price":final_price}



@app.post("/password_checker")
def check_password_strength(password: str):
    
    import string
    

    lowercase = any(c.islower() for c in password)
    uppercase = any(c.isupper() for c in password)
    digit = any(c.isdigit() for c in password)
    special = any(c in string.punctuation for c in password)
    length = len(password)

    if length >= 8 and lowercase and uppercase and digit and special:
        strength = "Strong Password"
    elif length >= 6 and (uppercase or digit) and special:
        strength = "Medium Password"
    else:
        strength = "Weak Password"

    return {
        "password": password,
        "strength": strength
    }
    
@app.post("/salary")
def calculate_salary(hours:int,hourly_rate:int):
    gross = hours * hourly_rate
    
    if gross > 5000:
        tax = (10/100) * gross
    else:
        tax = (5/100) * gross
        
    final_net_salary = gross -tax 
    return final_net_salary
    


@app.get("/items/{item_id}")
async def read_item(item_id: int):
    # FastAPI automatically converts item_id to an integer because of the type hint!
    return {"item_id": item_id, "type": type(item_id).__name__}

print("Route /items/{item_id} added.")

# http://127.0.0.1:8000/items/5   

@app.get("/users/")
async def read_users(skip: int = 0, limit: int = 10):
    return {
        "skip": skip,
        "limit": limit,
        "data": ["user1", "user2", "user3"][skip : skip + limit]
    }

print("Route /users/ added.")

from schemas import Item, UserProfile
# 2. Create a POST route expecting this model
@app.post("/items/")
async def create_item(item: Item):
    # item is now a Pydantic object
    item_dict = item.dict()
    if item.tax:
        price_with_tax = item.price + item.tax
        item_dict.update({"price_with_tax": price_with_tax})
    return item_dict

print("POST Route /items/ added.")


# --- STEP 3: Use the Model in a Route ---
@app.post("/create-user/")
async def create_user(user: UserProfile):
    # At this point, FastAPI has already validated the data!

    # We can access data like a standard Python object
    user_message = f"User {user.username} created with email {user.email}"

    if user.age < 18:
        return {"status": "error", "message": "User is too young"}

    # We can also convert the model back to a dictionary
    return {
        "status": "success",
        "message": user_message,
        "received_data": user.dict()
    }

print("User route created. Try sending data to it!")




@app.get("/items-check/{item_id}", status_code=200)
async def read_item_check(item_id: int):
    
    from fastapi import HTTPException
    
    if item_id == 0:
        # Return a 404 Error
        raise HTTPException(status_code=404, detail="Item not found (ID cannot be 0)")
    return {"item_id": item_id}

print("Route /items-check/{item_id} added.")


from typing import Optional

from fastapi import Depends

# A simple dependency function
async def common_parameters(q: Optional[str] = None, skip: int = 0, limit: int = 100):
    return {"q": q, "skip": skip, "limit": limit}


# Using the dependency in a route
@app.get("/products/")
async def read_products(commons: dict = Depends(common_parameters)):
    return {"message": "Products retrieved", "params": commons}



@app.get("/orders/")
async def read_orders(commons: dict = Depends(common_parameters)):
    return {"message": "Orders retrieved", "params": commons}

print("Routes using Dependency Injection added.")


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
    
print("Server started! Go to http://127.0.0.1:8000/docs to see the Swagger UI.")


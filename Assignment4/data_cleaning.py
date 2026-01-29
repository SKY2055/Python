import uvicorn
import pandas as pd
from fastapi import FastAPI
from contextlib import asynccontextmanager

df_cleaned = None

def load_and_clean_data():
    """
    Loads the dataset from a CSV file and performs data cleaning operations.
    Returns a cleaned pandas DataFrame.
    """
    df = pd.read_csv("dataset.csv")

    # Drop rows where name is missing
    df = df.dropna(subset=["name"])

    # Fill missing age with mean
    mean_age = df["age"].mean()
    df["age"] = df["age"].fillna(mean_age)

    # Fill missing salary with mean
    mean_salary = df["salary"].mean()
    df["salary"] = df["salary"].fillna(mean_salary)

    # Fill missing department
    df["department"] = df["department"].fillna("Unknown")

    # Convert join_date to datetime
    df["join_date"] = pd.to_datetime(df["join_date"])

    # Backfill missing join_date
    df["join_date"] = df["join_date"].bfill()

    # Convert age and salary to integers
    df["age"] = df["age"].astype(int)
    df["salary"] = df["salary"].astype(int)

    # Add Bonus column
    df["Bonus"] = 0.1 * df["salary"]

    return df

# @asynccontextmanager: Decorator to create an asynchronous context manager using an async generator.
# Allows setup before 'yield' and cleanup after 'yield' in an 'async with' block.
"""
Sync = waiting in line at a single cashier. You can’t move until the person in front is done.
Async = placing an order, then going to do other stuff while you wait for your order to be ready.
"""

@asynccontextmanager
async def lifespan(app: FastAPI): 
    """
    This function runs once when the FastAPI app starts
    and once when it shuts down.
    """
    app.state.df_cleaned = load_and_clean_data()
    yield

app = FastAPI(
    title="Data Cleaner API",
    lifespan=lifespan # Startup hook: load data once when app starts
)

@app.get("/")
def root():
    return {"message": "Welcome to Data Cleaner API."}

@app.get("/employees")
def get_employees():
    """
    Returns the cleaned employee data as JSON.
    """
    return app.state.df_cleaned.to_dict(orient="records") # Convert DataFrame to a list of dictionaries for JSON response

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
    '''
    This block ensures the server only starts when this file is run directly 
    (not when it is imported as a module elsewhere).
    If true, it launches the FastAPI app using Uvicorn on localhost (127.0.0.1) at port 8000.
    '''
    
print("Server started! Go to http://127.0.0.1:8000/docs to see the Swagger UI.")
'''
This line prints a helpful message in the console after startup, 
pointing to the Swagger UI where the API can be tested and explored.
'''
import uvicorn
import nest_asyncio
from fastapi import FastAPI
from School.router import school_router
from Student.router import student_router
from Teacher.router import teacher_router
from databases import Base, engine
import requests

# 1. Create the App instance
app = FastAPI(title="School Management API")

Base.metadata.create_all(bind=engine)

# 2. Define a Path Operation (Route)
@app.get("/")
def root():
    return {"message": "Hello World, welcome to FastAPI!"}

app.include_router(school_router)
app.include_router(student_router)
app.include_router(teacher_router)



if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)

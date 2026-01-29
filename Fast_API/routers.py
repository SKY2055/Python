import uvicorn
import nest_asyncio
from fastapi import FastAPI, Depends
import requests
from sqlalchemy.orm import sessionmaker, Session
from databases import get_db, Base,engine

from schemas import ProductCreate, ProductModel

app = FastAPI()


Base.metadata.create_all(bind=engine)

@app.get("/router")
def api_url():
    api_url = ""
    return "Hello, World"

@app.get("/products/")
async def read_products(
    db: Session = Depends(get_db)
):
    # You can now use 'db' to query the database
    # products = db.query(ProductModel).all()

    return {
        "message": "Products retrieved",
        "params": "commons",
        "db_status": "Database session is active"
    }

@app.get("/orders/")
async def read_orders(
    db: Session = Depends(get_db)
):
    return {
        "message": "Orders retrieved",
        "params": "commons",
        "db_status": "Database session is active"
    }

print("Routes using Dependency Injection and SQLite added.")

@app.post("/products")
def create_product(
    product: ProductCreate,
    db: Session = Depends(get_db)
):
    new_product = ProductModel(
        name=product.name,
        description=product.description,
        price=product.price,
        quantity=product.quantity
    )

    db.add(new_product)      # stage the object
    db.commit()              # save to DB
    db.refresh(new_product)  # get generated ID

    return new_product


@app.get("/favicon.ico")
def api():
    return 

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)


from pydantic import BaseModel
from typing import Optional

# 1. Define the Data Model
class Item(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    tax: Optional[float] = None

class UserProfile(BaseModel):
    username: str
    email: str
    age: int
    is_active: bool = True  
    bio: Optional[str] = None
    


from databases import Base
from sqlalchemy import Column, Integer, String, Float

class ProductModel(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    description = Column(String, nullable=True)
    price = Column(Float, nullable=False)
    quantity = Column(Integer, default=0)
    
from pydantic import BaseModel

class ProductCreate(BaseModel):
    name: str
    description: str | None = None
    price: float
    quantity: int = 0
from pydantic import BaseModel, EmailStr, Field


class User(BaseModel):
    id: int = Field(...,title="hhhgg", description="The unique ID of the user", gt=0)
    name: str = Field(...,description="The unique ID of the user", min_length=2, max_length=50)
    email: EmailStr
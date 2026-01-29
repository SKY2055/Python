from fastapi import APIRouter
from sqlalchemy.orm import sessionmaker, Session
from fastapi import Depends
from School.schema import SchoolCreate, SchoolResponse
from databases import get_db, Base, engine
from School.models import School


# Create a router instance
school_router = APIRouter(
    prefix="/school",
    tags=["school"],
    responses={404: {"description": "Not found"}},
)


@school_router.get("/dashboard")
async def read_admin_dashboard(db: Session=Depends(get_db)):
    data =db.query(School).all()
    return {"data": data, "access": "full"}

@school_router.post("/create School")
def create_school(
    school: SchoolCreate,
    db: Session = Depends(get_db)
    ):
    new_create = School(
        name=school.name,
        address=school.address,
        phone=school.phone,
        email=school.email
    )

    db.add(new_create)      # stage the object
    db.commit()              # save to DB
    db.refresh(new_create)  # get generated ID

    return new_create

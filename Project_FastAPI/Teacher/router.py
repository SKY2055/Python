from fastapi import APIRouter
from sqlalchemy.orm import sessionmaker, Session
from fastapi import Depends
from Teacher.schema import TeacherCreate, TeacherResponse
from databases import get_db, Base, engine
from Teacher.models import Teacher

# Create a router instance
teacher_router = APIRouter(
    prefix="/teacher",
    tags=["teacher"],
    responses={404: {"description": "Not found"}},
)


@teacher_router.get("/dashboard")
async def read_admin_dashboard(db: Session=Depends(get_db)):
    data =db.query(Teacher).all()
    return {"data": data, "access": "full"}

@teacher_router.post("/Create Teacher")
def create_teacher(
    teacher: TeacherCreate,
    db: Session = Depends(get_db)
    ):
    new_create = Teacher(
        first_name = teacher.first_name,
        last_name = teacher.last_name,
        email = teacher.email,
        subject = teacher.subject,
        hire_date = teacher.hire_date,
        school_id = teacher.school_id
    )

    db.add(new_create)      # stage the object
    db.commit()              # save to DB
    db.refresh(new_create)  # get generated ID

    return new_create

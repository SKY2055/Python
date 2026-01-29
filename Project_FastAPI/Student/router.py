from fastapi import APIRouter
from sqlalchemy.orm import sessionmaker, Session
from fastapi import Depends
from Student.schema import StudentCreate, StudentResponse
from databases import get_db
from Student.models import Student

# Create a router instance
student_router = APIRouter(
    prefix="/student",
    tags=["student"],
    responses={404: {"description": "Not found"}},
)


@student_router.get("/dashboard")
async def read_admin_dashboard(db: Session=Depends(get_db)):
    data =db.query(Student).all()
    return {"data": data, "access": "full"}
    

@student_router.post("/create Student")
def create_student(
    student: StudentCreate,
    db: Session = Depends(get_db)
    ):
    new_create = Student(
        first_name = student.first_name,
        last_name = student.last_name,
        email = student.email,
        grade = student.grade,
        enrollment_date = student.enrollment_date,
        school_id = student.school_id
    )

    db.add(new_create)      # stage the object
    db.commit()              # save to DB
    db.refresh(new_create)  # get generated ID

    return new_create

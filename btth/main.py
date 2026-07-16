from fastapi import FastAPI, Depends, status
from sqlalchemy.orm import Session
from database import Base, engine, get_db, SessionLocal
from models import Department, Student, Course, Enrollment
from schemas import StudentDetailResponse, EnrollmentCreate
from service import get_student_detail, create_enrollment

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Student Course API")

db = SessionLocal()

if db.query(Department).count() == 0:
    d1 = Department(name="CNTT")
    d2 = Department(name="Kinh tế")
    db.add_all([d1, d2])
    db.commit()

if db.query(Student).count() == 0:
    s1 = Student(full_name="Nguyễn Văn A", status="ACTIVE", department_id=1)
    s2 = Student(full_name="Trần Thị B", status="INACTIVE", department_id=2)
    db.add_all([s1, s2])
    db.commit()

if db.query(Course).count() == 0:
    c1 = Course(name="Python", status="OPEN")
    c2 = Course(name="FastAPI", status="OPEN")
    c3 = Course(name="Java", status="CLOSED")
    db.add_all([c1, c2, c3])
    db.commit()

if db.query(Enrollment).count() == 0:
    e1 = Enrollment(student_id=1, course_id=1)
    db.add(e1)
    db.commit()

db.close()

@app.get("/students/{student_id}", response_model=StudentDetailResponse)
def student_detail(student_id: int, db: Session = Depends(get_db)):
    return get_student_detail(student_id, db)

@app.post("/enrollments", status_code=status.HTTP_201_CREATED)
def enrollment(data: EnrollmentCreate, db: Session = Depends(get_db)):
    return create_enrollment(data, db)
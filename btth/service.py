from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from models import Student, Department, Course, Enrollment

def get_student_detail(student_id: int, db: Session):
    student = db.query(Student).filter(Student.id == student_id).first()

    if student is None:
        raise HTTPException(status_code=404, detail="Sinh viên không tồn tại")

    department = db.query(Department).filter(Department.id == student.department_id).first()

    enrollments = db.query(Enrollment).filter(Enrollment.student_id == student.id).all()

    courses = []

    for enrollment in enrollments:
        course = db.query(Course).filter(Course.id == enrollment.course_id).first()
        if course:
            courses.append(course)

    return {
        "id": student.id,
        "full_name": student.full_name,
        "status": student.status,
        "department": department,
        "courses": courses
    }

def create_enrollment(data, db: Session):
    student = db.query(Student).filter(Student.id == data.student_id).first()

    if student is None:
        raise HTTPException(status_code=404, detail="Sinh viên không tồn tại")

    if student.status != "ACTIVE":
        raise HTTPException(status_code=400, detail="Sinh viên không hoạt động")

    course = db.query(Course).filter(Course.id == data.course_id).first()

    if course is None:
        raise HTTPException(status_code=404, detail="Khóa học không tồn tại")

    if course.status != "OPEN":
        raise HTTPException(status_code=400, detail="Khóa học đã đóng")

    check = db.query(Enrollment).filter(
        Enrollment.student_id == data.student_id,
        Enrollment.course_id == data.course_id
    ).first()

    if check:
        raise HTTPException(status_code=400, detail="Sinh viên đã đăng ký khóa học")

    enrollment = Enrollment(
        student_id=data.student_id,
        course_id=data.course_id
    )

    db.add(enrollment)
    db.commit()
    db.refresh(enrollment)

    return enrollment
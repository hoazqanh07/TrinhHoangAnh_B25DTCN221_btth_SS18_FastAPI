from pydantic import BaseModel, ConfigDict
from typing import List

class EnrollmentCreate(BaseModel):
    student_id: int
    course_id: int

class DepartmentResponse(BaseModel):
    id: int
    name: str

    model_config = ConfigDict(from_attributes=True)

class CourseResponse(BaseModel):
    id: int
    name: str
    status: str

    model_config = ConfigDict(from_attributes=True)

class StudentDetailResponse(BaseModel):
    id: int
    full_name: str
    status: str
    department: DepartmentResponse
    courses: List[CourseResponse]

    model_config = ConfigDict(from_attributes=True)
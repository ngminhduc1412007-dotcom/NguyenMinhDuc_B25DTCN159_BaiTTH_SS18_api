from pydantic import BaseModel
from schemas.department import DepartmentResponse
from schemas.course import CourseResponse

class StudentResponse(BaseModel):
    id: int
    full_name: str
    status: str
    department: DepartmentResponse
    courses: list[CourseResponse]

    class Config:
        from_attributes = True
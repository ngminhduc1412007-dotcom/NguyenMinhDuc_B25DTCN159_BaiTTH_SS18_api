from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from schemas.student import StudentResponse
from schemas.course import CourseResponse
from schemas.enrollment import EnrollmentCreate, EnrollmentResponse
from services import (
    get_student_by_id_service,
    get_course_by_id_service,
    check_enrollment_service,
    create_enrollment_service,
    get_student_detail_service
)

app = FastAPI()

@app.get("/students/{student_id}")
def get_student(student_id: int, db: Session = Depends(get_db)):
    student = get_student_detail_service(db, student_id)

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    courses = []
    
    for enrollment in student.enrollments:
        courses.append(
            CourseResponse(
                id=enrollment.course.id,
                name=enrollment.course.name
            )
        )

    return StudentResponse(
        id=student.id,
        full_name=student.full_name,
        status=student.status,
        department=student.department,
        courses=courses
    )

@app.post("/enrollments", response_model=EnrollmentResponse, status_code=status.HTTP_201_CREATED)
def create_enrollment(new_enrollment: EnrollmentCreate, db: Session = Depends(get_db)):
    student = get_student_by_id_service(db, new_enrollment.student_id)
    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    if student.status != "ACTIVE":
        raise HTTPException(
            status_code=400,
            detail="Student is inactive"
        )

    course = get_course_by_id_service(db, new_enrollment.course_id)

    if course is None:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    if course.status != "OPEN":
        raise HTTPException(
            status_code=400,
            detail="Course is closed"
        )

    enrollment = check_enrollment_service(db, new_enrollment.student_id, new_enrollment.course_id)

    if enrollment:
        raise HTTPException(
            status_code=400,
            detail="Student already enrolled"
        )

    return create_enrollment_service(db, new_enrollment)
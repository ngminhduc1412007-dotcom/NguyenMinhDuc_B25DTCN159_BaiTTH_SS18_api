from sqlalchemy.orm import Session, joinedload
from models.student import Student
from models.course import Course
from models.enrollment import Enrollment
from schemas.enrollment import EnrollmentCreate

def get_student_by_id_service(db: Session, student_id: int):
    student = db.query(Student).filter(Student.id == student_id).first()
    return student

def get_course_by_id_service(db: Session, course_id: int):
    course = db.query(Course).filter(Course.id == course_id).first()
    return course

def check_enrollment_service(db: Session, student_id: int, course_id: int):
    enrollment = db.query(Enrollment).filter(
        Enrollment.student_id == student_id,
        Enrollment.course_id == course_id
    ).first()
    return enrollment

def create_enrollment_service(db: Session, new_enrollment: EnrollmentCreate):
    enrollment = Enrollment(**new_enrollment.model_dump())
    try:
        db.add(enrollment)
        db.commit()
        db.refresh(enrollment)
        return enrollment
    except:
        db.rollback()
        raise

def get_student_detail_service(db: Session, student_id: int):
    student = db.query(Student).options(
        joinedload(Student.department),
        joinedload(Student.enrollments).joinedload(Enrollment.course)
    ).filter(Student.id == student_id).first()
    return student
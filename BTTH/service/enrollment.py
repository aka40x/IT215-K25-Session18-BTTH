from sqlalchemy.orm import Session

from models.enrollment import Enrollment


def find_enrollments_by_student(db: Session, student_id: int):
    return db.query(Enrollment).filter(Enrollment.student_id == student_id).all()


def find_enrollment(db: Session, student_id: int, course_id: int):
    return (
        db.query(Enrollment)
        .filter(Enrollment.student_id == student_id, Enrollment.course_id == course_id)
        .first()
    )


def create_enrollment(db: Session, student_id: int, course_id: int):
    try:
        new_enrollment = Enrollment(student_id=student_id, course_id=course_id)
        db.add(new_enrollment)
        db.commit()
        db.refresh(new_enrollment)
        return new_enrollment
    except Exception:
        db.rollback()
        raise

from sqlalchemy.orm import Session

from models.course import Course


def find_course_by_id(db: Session, course_id: int):
    return db.query(Course).filter(Course.id == course_id).first()

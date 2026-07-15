from sqlalchemy.orm import Session

from models.department import Department


def find_department_by_id(db: Session, department_id: int):
    return db.query(Department).filter(Department.id == department_id).first()

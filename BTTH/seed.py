from database import SessionLocal, Base, engine
from models.department import Department
from models.student import Student
from models.course import Course
from models.enrollment import Enrollment

Base.metadata.create_all(bind=engine)

db = SessionLocal()

if db.query(Department).count() == 0:
    db.add_all([
        Department(name="Công nghệ thông tin"),
        Department(name="Kinh doanh"),
    ])
    db.commit()

if db.query(Student).count() == 0:
    db.add_all([
        Student(full_name="Nguyễn Văn A", status="ACTIVE", department_id=1),
        Student(full_name="Trần Thị B", status="INACTIVE", department_id=2),
        Student(full_name="Lê Văn C", status="ACTIVE", department_id=1),
    ])
    db.commit()

if db.query(Course).count() == 0:
    db.add_all([
        Course(name="Lập trình Python", status="OPEN"),
        Course(name="Cơ sở dữ liệu", status="OPEN"),
        Course(name="Thiết kế web cơ bản", status="CLOSED"),
    ])
    db.commit()

if db.query(Enrollment).count() == 0:
    db.add(Enrollment(student_id=1, course_id=1))
    db.commit()

db.close()

print("Seed dữ liệu thành công")

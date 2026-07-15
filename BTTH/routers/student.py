from fastapi import APIRouter, Request, Depends
from sqlalchemy.orm import Session

from database import get_db
from service.student import find_student_by_id
from service.department import find_department_by_id
from service.enrollment import find_enrollments_by_student
from service.course import find_course_by_id
from schemas.student import StudentOut
from schemas.department import DepartmentOut
from schemas.course import CourseOut
from responds.oneforall import custom_response

router = APIRouter(prefix="/students", tags=["Student"])


@router.get("/{student_id}")
def get_student_detail(student_id: int, request: Request, db: Session = Depends(get_db)):
    student = find_student_by_id(db, student_id)
    if student is None:
        return custom_response(request, 404, "Không tìm thấy sinh viên", "Not Found", None)

    department = find_department_by_id(db, student.department_id)

    student_enrollments = find_enrollments_by_student(db, student_id)

    enrolled_courses = []
    for enrollment in student_enrollments:
        course = find_course_by_id(db, enrollment.course_id)
        if course is not None:
            enrolled_courses.append(CourseOut.model_validate(course).model_dump())

    data = {
        "student": StudentOut.model_validate(student).model_dump(),
        "department": DepartmentOut.model_validate(department).model_dump() if department else None,
        "courses": enrolled_courses,
    }

    return custom_response(request, 200, "Lấy thông tin sinh viên thành công", None, data)

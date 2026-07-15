from fastapi import APIRouter, Request, Depends
from sqlalchemy.orm import Session

from database import get_db
from schemas.enrollment import EnrollmentCreate, EnrollmentOut
from service.student import find_student_by_id
from service.course import find_course_by_id
from service.enrollment import find_enrollment, create_enrollment
from responds.oneforall import custom_response

router = APIRouter(prefix="/enrollments", tags=["Enrollment"])


@router.post("")
def register_enrollment(payload: EnrollmentCreate, request: Request, db: Session = Depends(get_db)):
    student = find_student_by_id(db, payload.student_id)
    if student is None:
        return custom_response(request, 404, "Sinh viên không tồn tại", "Not Found", None)

    if student.status != "ACTIVE":
        return custom_response(request, 400, "Sinh viên không ở trạng thái ACTIVE", "Bad Request", None)

    course = find_course_by_id(db, payload.course_id)
    if course is None:
        return custom_response(request, 404, "Khóa học không tồn tại", "Not Found", None)

    if course.status != "OPEN":
        return custom_response(request, 400, "Khóa học không ở trạng thái OPEN", "Bad Request", None)

    existing_enrollment = find_enrollment(db, payload.student_id, payload.course_id)
    if existing_enrollment is not None:
        return custom_response(request, 400, "Sinh viên đã đăng ký khóa học này rồi", "Bad Request", None)

    try:
        new_enrollment = create_enrollment(db, payload.student_id, payload.course_id)
    except Exception:
        return custom_response(request, 500, "Đăng ký khóa học thất bại", "Internal Server Error", None)

    return custom_response(
        request, 201, "Đăng ký khóa học thành công", None,
        EnrollmentOut.model_validate(new_enrollment).model_dump(),
    )

from fastapi import FastAPI, status, Request, HTTPException
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, Any
from fastapi.exceptions import HTTPException, RequestValidationError
from fastapi.responses import JSONResponse

app = FastAPI()

class CreateCourse(BaseModel):
    id: int
    course_name: str = Field(gt=5)
    duration_hours: int = Field(gt=0)
    price: int = Field(gt=0)
    status: bool = "active"
    created_at: str

class BaseResponse(BaseModel):
    status_code: int
    message: str
    data: Optional[Any]
    errors: Optional[Any]
    timestamp: str
    path: str

courses_db = [
    {"id": 1, "course_name": "FastAPI Masterclass", "duration_hours": 32, "price": 1500000, "status": "active", "created_at": "2026-07-01T02:00:00Z"},
    {"id": 2, "course_name": "NextJS Next-Level", "duration_hours": 45, "price": 1800000, "status": "active", "created_at": "2026-07-01T03:15:00Z"}
]

def create_response(req: Request, status_code: int, message: str, data = None, errors = None):
    return BaseResponse(
        status_code= status_code,
        message= message,
        data = data,
        errors = errors,
        timestamp= datetime.now().isoformat(),
        path = req.url.path
    )

@app.get('/courses')
def get_all(req: Request):
    return create_response(req, status.HTTP_200_OK, "Lấy danh sách khóa học thành công!",courses_db)

@app.post('/courses')
def create_course(new_course: CreateCourse,req: Request):
    course = {
        "course_name": new_course.course_name,
        "duration_hours": new_course.duration_hours,
        "price": new_course.price
    }
    courses_db.append(course)
    return create_response(req, status.HTTP_201_CREATED, "Tạo mới khóa học thành công!",course)

@app.delete('/courses'/{courses_db})
def delete_course(course_id: int,req: Request):
    for course in courses_db:
        if course["id"] == course_id:
            courses_db.remove(course)
            return create_response(req, status.HTTP_200_OK, "Xóa khóa học thành công!")
    return create_response(req, status.HTTP_404_NOT_FOUND, "Lỗi: Không tìm thấy mã khóa học yêu cầu để xóa!",None,"ERR-EDU-02: Target course ID can not be found.")
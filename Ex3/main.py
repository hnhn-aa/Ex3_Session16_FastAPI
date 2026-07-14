from fastapi import FastAPI, status
from schemas import (
    EnrollmentCreate,
    EnrollmentResponse,
    StudentCoursesResponse
)

app = FastAPI()

@app.post("/enrollments", response_model=EnrollmentResponse, status_code=status.HTTP_201_CREATED)
def create_enrollment(enrollment: EnrollmentCreate):
    pass

@app.get("/students/{student_id}/courses", response_model=StudentCoursesResponse)
def get_student_courses(student_id: int):
    pass
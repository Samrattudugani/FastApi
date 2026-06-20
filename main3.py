from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, EmailStr

app = FastAPI()

students = []
courses = []
enrollments = []

class Student(BaseModel):
    id: int
    name: str
    email: EmailStr

class Course(BaseModel):
    id: int
    course_name: str

class Enrollment(BaseModel):
    student_id: int
    course_id: int

@app.get("/")
def home():
    return {"message": "Student Course API is running"}

@app.post("/students", status_code=status.HTTP_201_CREATED)
def add_student(student: Student):
    students.append(student)
    return {"message": "Student added successfully", "student": student}

@app.post("/courses", status_code=status.HTTP_201_CREATED)
def add_course(course: Course):
    courses.append(course)
    return {"message": "Course added successfully", "course": course}

@app.post("/enroll", status_code=status.HTTP_201_CREATED)
def enroll_student(enrollment: Enrollment):
    student_exists = any(s.id == enrollment.student_id for s in students)
    course_exists = any(c.id == enrollment.course_id for c in courses)

    if not student_exists:
        raise HTTPException(status_code=404, detail="Student not found")

    if not course_exists:
        raise HTTPException(status_code=404, detail="Course not found")

    enrollments.append(enrollment)
    return {"message": "Student enrolled successfully", "enrollment": enrollment}

@app.get("/students/{id}/courses")
def get_student_courses(id: int):
    student = next((s for s in students if s.id == id), None)

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    course_ids = [e.course_id for e in enrollments if e.student_id == id]
    student_courses = [c for c in courses if c.id in course_ids]

    return {
        "student": student,
        "courses": student_courses
    }
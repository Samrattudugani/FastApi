from fastapi import FastAPI, status
from pydantic import BaseModel, EmailStr

app = FastAPI()


















# students = []

# class Student(BaseModel):
#     id: int
#     name: str
#     email: EmailStr
#     branch: str

# @app.get("/")
# def home():
#     return {"message": "Student API is running"}

# @app.get("/students", status_code=status.HTTP_200_OK)
# def get_students():
#     return students

# @app.post("/students", status_code=status.HTTP_201_CREATED)
# def add_student(student: Student):
#     students.append(student)
#     return {"message": "Student added successfully", "student": student}
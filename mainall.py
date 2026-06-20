# # from fastapi import FastAPI

# # app = FastAPI()

# # @app.get("/")
# # def home():
# #     return {"message": "Hello samrat"}

# # @app.get("/about")
# # def about():
# #     return {"name": "Kruthika", "course": "AIML"}

# # # conda activate fastapi_env
# # # python -m uvicorn main:app --reload 

# # TASK - 1 
# #Student API (Beginner) 
# # User Story As an admin, I want to create and view student records through FastAPI so that student 
# # information can be managed using APIs. 
# from fastapi import FastAPI, status
# from pydantic import BaseModel, EmailStr

# app = FastAPI()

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
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, EmailStr, Field
from typing import Optional

app = FastAPI()

products = []
students = []
courses = []
enrollments = []
books = []
members = []
borrow_records = []


class Product(BaseModel):
    id: int
    name: str
    price: float = Field(gt=0)
    quantity: int = Field(ge=0)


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


class Book(BaseModel):
    id: int
    title: str
    author: str
    available_copies: int = Field(ge=0)


class Member(BaseModel):
    id: int
    name: str
    email: EmailStr


class BorrowRecord(BaseModel):
    id: int
    member_id: int
    book_id: int
    borrow_date: str
    return_date: Optional[str] = None


@app.get("/")
def home():
    return {"message": "FastAPI Tasks 2, 3, and 4 are running"}


@app.get("/products")
def get_products():
    return products


@app.post("/products", status_code=status.HTTP_201_CREATED)
def add_product(product: Product):
    for p in products:
        if p.id == product.id:
            raise HTTPException(status_code=400, detail="Product ID already exists")
    products.append(product)
    return {"message": "Product added successfully", "product": product}


@app.put("/products/{id}")
def update_product(id: int, updated_product: Product):
    for index, product in enumerate(products):
        if product.id == id:
            products[index] = updated_product
            return {"message": "Product updated successfully", "product": updated_product}
    raise HTTPException(status_code=404, detail="Product not found")


@app.delete("/products/{id}")
def delete_product(id: int):
    for product in products:
        if product.id == id:
            products.remove(product)
            return {"message": "Product deleted successfully"}
    raise HTTPException(status_code=404, detail="Product not found")


@app.post("/students", status_code=status.HTTP_201_CREATED)
def add_student(student: Student):
    for s in students:
        if s.id == student.id:
            raise HTTPException(status_code=400, detail="Student ID already exists")
    students.append(student)
    return {"message": "Student added successfully", "student": student}


@app.post("/courses", status_code=status.HTTP_201_CREATED)
def add_course(course: Course):
    for c in courses:
        if c.id == course.id:
            raise HTTPException(status_code=400, detail="Course ID already exists")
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

    student_course_ids = [
        e.course_id for e in enrollments if e.student_id == id
    ]

    student_courses = [
        c for c in courses if c.id in student_course_ids
    ]

    return {
        "student": student,
        "courses": student_courses
    }


@app.get("/books")
def get_books():
    return books


@app.post("/books", status_code=status.HTTP_201_CREATED)
def add_book(book: Book):
    books.append(book)
    return {"message": "Book added successfully", "book": book}


@app.put("/books/{id}")
def update_book(id: int, updated_book: Book):
    for index, book in enumerate(books):
        if book.id == id:
            books[index] = updated_book
            return {"message": "Book updated successfully", "book": updated_book}
    raise HTTPException(status_code=404, detail="Book not found")


@app.delete("/books/{id}")
def delete_book(id: int):
    for book in books:
        if book.id == id:
            books.remove(book)
            return {"message": "Book deleted successfully"}
    raise HTTPException(status_code=404, detail="Book not found")


@app.get("/members")
def get_members():
    return members


@app.post("/members", status_code=status.HTTP_201_CREATED)
def add_member(member: Member):
    members.append(member)
    return {"message": "Member added successfully", "member": member}


@app.post("/borrow", status_code=status.HTTP_201_CREATED)
def borrow_book(record: BorrowRecord):
    book = next((b for b in books if b.id == record.book_id), None)
    member = next((m for m in members if m.id == record.member_id), None)

    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    if not member:
        raise HTTPException(status_code=404, detail="Member not found")
    if book.available_copies <= 0:
        raise HTTPException(status_code=400, detail="Book not available")

    book.available_copies -= 1
    borrow_records.append(record)

    return {"message": "Book borrowed successfully", "record": record}


@app.put("/return/{record_id}")
def return_book(record_id: int, return_date: str):
    record = next((r for r in borrow_records if r.id == record_id), None)

    if not record:
        raise HTTPException(status_code=404, detail="Borrow record not found")

    if record.return_date is not None:
        raise HTTPException(status_code=400, detail="Book already returned")

    record.return_date = return_date

    book = next((b for b in books if b.id == record.book_id), None)
    if book:
        book.available_copies += 1

    return {"message": "Book returned successfully", "record": record}


@app.get("/borrow-history")
def get_borrow_history():
    return borrow_records


@app.get("/available-books")
def get_available_books():
    return [book for book in books if book.available_copies > 0]


@app.get("/search-books")
def search_books(keyword: str):
    result = [
        book for book in books
        if keyword.lower() in book.title.lower()
        or keyword.lower() in book.author.lower()
    ]
    return result
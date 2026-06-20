from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, EmailStr, Field
from typing import Optional

app = FastAPI()

books = []
members = []
borrow_records = []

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
    return {"message": "Library API is running"}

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
    return [
        book for book in books
        if keyword.lower() in book.title.lower()
        or keyword.lower() in book.author.lower()
    ]
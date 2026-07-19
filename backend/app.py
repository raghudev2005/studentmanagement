from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Optional

class Student(BaseModel):
    id: int
    first_name: str = Field(..., json_schema_extra={"example": "John"})
    last_name: str = Field(..., json_schema_extra={"example": "Doe"})
    email: str = Field(..., json_schema_extra={"example": "john.doe@example.com"})
    grade: str = Field(..., json_schema_extra={"example": "A"})

class StudentCreate(BaseModel):
    first_name: str
    last_name: str
    email: str
    grade: str

class StudentUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[str] = None
    grade: Optional[str] = None

app = FastAPI(title="Student Management API", version="0.1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

students: List[Student] = [
    Student(id=1, first_name="Alice", last_name="Smith", email="alice@example.com", grade="A"),
    Student(id=2, first_name="Bob", last_name="Johnson", email="bob@example.com", grade="B"),
]
next_student_id = 3

@app.get("/students", response_model=List[Student])
def list_students():
    return students

@app.post("/students", response_model=Student, status_code=201)
def create_student(student: StudentCreate):
    global next_student_id
    new_student = Student(id=next_student_id, **student.model_dump())
    students.append(new_student)
    next_student_id += 1
    return new_student

@app.get("/students/{student_id}", response_model=Student)
def get_student(student_id: int):
    for student in students:
        if student.id == student_id:
            return student
    raise HTTPException(status_code=404, detail="Student not found")

@app.put("/students/{student_id}", response_model=Student)
def update_student(student_id: int, student_update: StudentUpdate):
    for index, student in enumerate(students):
        if student.id == student_id:
            update_data = student_update.model_dump(exclude_unset=True)
            updated = student.model_copy(update=update_data)
            students[index] = updated
            return updated
    raise HTTPException(status_code=404, detail="Student not found")

@app.delete("/students/{student_id}", status_code=204)
def delete_student(student_id: int):
    for index, student in enumerate(students):
        if student.id == student_id:
            students.pop(index)
            return
    raise HTTPException(status_code=404, detail="Student not found")

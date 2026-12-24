from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select

from database import get_db
from models import Student
from schemas import StudentCreate, StudentResponse

app = FastAPI()

@app.post("/students", response_model=StudentResponse, status_code=201)
def create_student(student: StudentCreate, db: Session = Depends(get_db)):
    existing_student = db.execute(
        select(Student).where(Student.email == student.email)
    ).scalars().first()
    if existing_student:
        raise HTTPException(
            status_code=409,
            detail="ამ email-ით სტუდენტი უკვე არსებობს"
        )
    new_student = Student(
        first_name=student.first_name,
        last_name=student.last_name,
        email=student.email,
        age=student.age,
        gpa=student.gpa
    )
    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student

@app.get("/students", response_model=list[StudentResponse])
def get_students(db: Session = Depends(get_db)):
    result = db.execute(select(Student))
    students = result.scalars().all()
    return students

@app.get("/students/{student_id}", response_model=StudentResponse)
def get_student(student_id: int, db: Session = Depends(get_db)):
    student = db.execute(
        select(Student).where(Student.id == student_id)
    )
    student = student.scalars().first()
    if not student:
        raise HTTPException(
            status_code=404,
            detail="სტუდენტი ვერ მოიძებნა"
        )
    return student

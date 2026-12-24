from sqlalchemy import Integer, String, Float
from sqlalchemy.orm import Mapped, mapped_column, MappedColumn
from database import Base

class Student(Base):
    __tablename__ = 'student'
    id: Mapped[int]= mapped_column('id', Integer, primary_key=True)
    first_name: Mapped[str] = mapped_column('first_name', String(50))
    last_name: Mapped[str] = mapped_column('last_name', String(50))
    email: Mapped[str] = mapped_column('email', String(100), unique=True)
    age: Mapped[int] = mapped_column('age', Integer)
    gpa: Mapped[float] = mapped_column('gpa', Float)


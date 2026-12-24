from pydantic import BaseModel, ConfigDict, Field, field_validator

class StudentCreate(BaseModel):
    first_name: str = Field(min_length=2, max_length=50)
    last_name: str = Field(min_length=2, max_length=50)
    email: str = Field(min_length=5, max_length=100)
    age: int = Field(ge=16, le=100)
    gpa: float = Field(ge=0.0, le=4.0)

    @field_validator('first_name', 'last_name')
    @classmethod
    def validate_names(cls, value):
        return value.strip().capitalize()
    @field_validator('email')
    @classmethod
    def validate_email(cls, value):
        value = value.strip().lower()
        if "@" not in value:
            raise ValueError("Email უნდა შეიცავდეს @ სიმბოლოს")
        if "." not in value.split("@")[1]:
            raise ValueError('Email უნდა შეიცავდეს წერტილს @-ის შემდეგ')
        return value

class StudentResponse(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: str
    age: int
    gpa: float

    model_config = ConfigDict(from_attributes=True)

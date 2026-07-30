from pydantic import BaseModel, Field, EmailStr

class CreateUserSchema(BaseModel):
    name: str = Field(min_length=2, max_length=30, pattern=r"^[a-zA-Z0-9]+$")
    email: EmailStr
    password: str = Field(min_length=8, max_length=100)

class GetUserSchema(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=100)
from pydantic import BaseModel, EmailStr, Field


class UserRegisterRequest(BaseModel):
  name : str = Field(min_length=3,max_length=50)
  age: int = Field(ge=18,le=100)
  gender: str
  mobile_no : str = Field(min_length=10,max_length=12)
  email_id: EmailStr
  password: str = Field(min_length=8)

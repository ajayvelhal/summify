import datetime
import os
from pathlib import Path
from typing import Literal

from dotenv import load_dotenv
from pydantic import BaseModel, EmailStr, Field, field_validator

load_dotenv(Path(__file__).resolve().parents[2] / ".env")

MIN_AGE_YEARS = int(os.environ.get("MIN_AGE_YEARS", 18))


class UserRegisterRequest(BaseModel):
  name : str = Field(min_length=3,max_length=50)
  dob : datetime.date = Field()
  gender: Literal["female", "male", "non-binary", "undisclosed"]
  mobile_no : str = Field(min_length=10,max_length=12)
  email_id: EmailStr
  password: str = Field(min_length=8)
  role_id: int = Field()

  @field_validator("dob")
  @classmethod
  def validate_dob(cls, value: datetime.date) -> datetime.date:
    today = datetime.date.today()
    if value < datetime.date(1900, 1, 1):
      raise ValueError("dob must be on or after 1900-01-01")
    if value > today:
      raise ValueError("dob cannot be in the future")
    try:
      cutoff = today.replace(year=today.year - MIN_AGE_YEARS)
    except ValueError:
      cutoff = today.replace(month=2, day=28, year=today.year - MIN_AGE_YEARS)
    if value > cutoff:
      raise ValueError(f"must be at least {MIN_AGE_YEARS} years old")
    return value

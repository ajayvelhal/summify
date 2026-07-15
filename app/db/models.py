from sqlmodel import Field,SQLModel
from typing import Optional
import datetime

class User(SQLModel, table=True):
    __tablename__: str = "User"
    id: int = Field(default=None, primary_key=True)
    name: str = Field(index=True, unique=True)
    email: str = Field(index=True, unique=True)
    hashed_password: str
    age: int = Field(index=True,)
    gender: str = Field(index = True)
    mobile_no :str = Field(unique=True)
    is_active: bool = Field(default=True)
    created_at: datetime.datetime = Field(default_factory=datetime.datetime.utcnow)


class APIKey(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="User.id")
    key: str = Field(index=True, unique=True)
    is_active: bool = Field(default=True)

class SummaryCache(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="User.id",nullable=True)
    url: str = Field(index=True)
    summary: str
    prompt: str
    tokens_used: int
    created_at: str = Field(default=None)

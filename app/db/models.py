from sqlmodel import Field,SQLModel
from typing import Optional
import datetime

class User(SQLModel, table=True):
    __tablename__: str = "users"
    user_id: int = Field(default=None, primary_key=True)
    name: str = Field(index=True, unique=True)
    email: str = Field(index=True, unique=True)
    hashed_password: str
    date_of_birth: datetime.date = Field(default=None)
    gender: str = Field(index = True)
    mobile_no :str = Field(unique=True)
    is_active: bool = Field(default=True)
    created_at: datetime.datetime = Field(default_factory=datetime.datetime.utcnow)
    role_id: int = Field(foreign_key="roles.role_id", nullable=False)

class Roles(SQLModel,table = True):
    __tablename__: str = "roles"
    role_id: int = Field(default=None,primary_key= True)
    role_name: str = Field(index=True, unique=True)
    created_by: Optional[int] = Field(default=None)
    created_at: datetime.datetime = Field(default_factory=datetime.datetime.utcnow)
    updated_at: datetime.datetime = Field(default_factory=datetime.datetime.utcnow)

class SystemPrompts(SQLModel,table = True):
    __tablename__: str = "system_prompts"
    id: int = Field(default=None,primary_key= True)
    role_id: int = Field(foreign_key="roles.role_id", nullable=False)
    prompt: str = Field(index=True, unique=True)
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

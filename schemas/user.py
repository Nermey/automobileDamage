"""Файл содержит описание модели user"""
from pydantic import BaseModel, Field
from typing import Optional


class User(BaseModel):
    email: str
    password: str
    is_admin: Optional[bool] = Field(default=False)
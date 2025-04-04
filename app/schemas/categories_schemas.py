from pydantic import BaseModel, EmailStr
from datetime import datetime


class CategoriesCreatedSchemas(BaseModel):
    name_categories: str
    url: str

    class Config:
        from_attributes = True

class CategoriesResponseSchemas(BaseModel):
    id: int
    name_categories: str
    url: str
    created_at: datetime

class CategoriesSearchSchemas(BaseModel):
    id: int
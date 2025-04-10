from pydantic import BaseModel, EmailStr
from datetime import datetime


class CategoriesCreatedSchemas(BaseModel):
    name: str


    class Config:
        from_attributes = True

class CategoriesResponseSchemas(BaseModel):
    id: int
    name_categories: str
    created_at: datetime

class CategoriesSearchSchemas(BaseModel):
    id: int

class CategoriesGetAllSchemas(BaseModel):
    id: int
    name: str

    model_config = {
        "from_attributes": True
    }

class CategoriesNameValidateSchemas(BaseModel):
    name: str   
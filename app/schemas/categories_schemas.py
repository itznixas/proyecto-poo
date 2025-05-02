from pydantic import BaseModel, EmailStr
from datetime import datetime


class CategoriesCreatedSchemas(BaseModel):
    name: str


    class Config:
        from_attributes = True

class CategoriesResponseSchemas(BaseModel):
    id: int
    name: str
    created_at: datetime
    model_config = {
        "from_attributes": True
    }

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
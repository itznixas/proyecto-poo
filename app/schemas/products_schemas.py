from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from sqlmodel import Field, Column
from sqlalchemy import TIMESTAMP, DECIMAL, func
from app.schemas.categories_schemas import CategoriesGetAllSchemas
from decimal import Decimal


class ProductsCreatedSchemas(BaseModel):
    name: str
    description: str
    price: float = Field(sa_column=Column(DECIMAL(10, 2)))
    id_categories: int
    active:  Optional[bool] = True
    
class ProductsGetAllSchemas(BaseModel):
    id: int
    name: str
    description: str
    price: Decimal = Field(...)
    url: str
    category_id: int  
    active: bool
    created_at: datetime
    category: Optional[CategoriesGetAllSchemas] = None

    class Config:
        orm_mode = True

class ProductResponseSchemas(BaseModel):
    id: int
    name: str
    description: str
    price: Decimal = Field(...)
    url: str
    category_id: int 
    created_at: datetime
    model_config = {
        "from_attributes": True
    }



class ProductSearchSchemas(BaseModel):
    id: int

class ProductValidatorSchema(BaseModel):
    name: str


class ProductInCartSchema(BaseModel):
    id: int
    name: str
    price: float
    description: str
    price: float = Field(sa_column=Column(DECIMAL(10, 2)))
    image_url: Optional[str]

    class Config:
        orm_mode = True
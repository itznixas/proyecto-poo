from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional
from sqlmodel import Field, Column
from sqlalchemy import TIMESTAMP, DECIMAL, func

class ProductsCreatedSchemas(BaseModel):
    name: str
    description: str
    price: float = Field(sa_column=Column(DECIMAL(10, 2)))
    id_categories: int
    active:  Optional[bool] = True



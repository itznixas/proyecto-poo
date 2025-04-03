from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional


class ProductsCreatedSchemas(BaseModel):
    name: str
    description: str
    price: float = Field(sa_column=Column(DECIMAL(10, 2)))
    url: str
    id_categories: int
    active:  Optional[bool] = True

    
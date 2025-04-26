from sqlmodel import SQLModel, Field, Relationship, Column
from sqlalchemy import TIMESTAMP, DECIMAL, func
from typing import Optional, List
from datetime import datetime

from decimal import Decimal

class Products(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)  # Fix: Hacerlo opcional
    name: str = Field(index=True)
    description: str  
    price: Decimal = Field(sa_column=Column(DECIMAL(10, 2)))
    url: str  # Fix: No es necesario Field()
    category_id: int = Field(foreign_key="categories.id")
    active: bool = Field(default=True)
    created_at: datetime = Field(sa_column=Column(TIMESTAMP, server_default=func.now()))

    category: Optional["Categories"] = Relationship(back_populates="products")  
    order_details: List["OrderDetails"] = Relationship(back_populates="product")  # Fix: Nombre corregido

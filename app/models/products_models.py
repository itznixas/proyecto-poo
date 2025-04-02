from sqlmodel import SQLModel, Field, Relationship, Column
from sqlalchemy import TIMESTAMP, DECIMAL, func
from typing import Optional, List
from datetime import datetime


class Products(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    description: str
    price: float = Field(sa_column=Column(DECIMAL(10, 2)))
    url: str = Field()  # Fix: Se usa Field()
    category_id: int = Field(foreign_key="categories.id")  # Fix: Relación correcta
    active: bool = Field(default=True)  # Fix: Usar True en lugar de disable=False
    created_at: datetime = Field(sa_column=Column(TIMESTAMP, server_default=func.now()))

    category: Optional["Categories"] = Relationship(back_populates="products")  # Fix: Relación correcta
    order_details: List["OrderDetails"] = Relationship(back_populates="products")  # Fix: Relación con detalles

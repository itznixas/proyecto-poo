from sqlmodel import SQLModel, Field, Relationship, Column
from sqlalchemy import TIMESTAMP, DECIMAL, func
from typing import Optional, List
from datetime import datetime 


class OrderDetails(SQLModel, table=True): 
    id: Optional[int] = Field(default=None, primary_key=True)  # Fix: Hacerlo opcional
    count: int 
    unit_price: float = Field(sa_column=Column(DECIMAL(10, 2)))
    subtotal: float = Field(sa_column=Column(DECIMAL(10, 2)))
    products_id: int = Field(foreign_key="products.id")
    orders_id: int = Field(foreign_key="orders.id")
    created_at: datetime = Field(sa_column=Column(TIMESTAMP, server_default=func.now())) 

    product: Optional["Products"] = Relationship(back_populates="order_details")  # Fix: Nombre corregido
    order: Optional["Orders"] = Relationship(back_populates="order_details")  # Fix: Nombre corregido

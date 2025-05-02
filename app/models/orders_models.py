from sqlmodel import SQLModel, Field, Relationship, Column
from sqlalchemy import TIMESTAMP, DECIMAL, func
from typing import Optional, List
from datetime import datetime
from decimal import Decimal


class Orders(SQLModel, table= True):
    id: int = Field(default=None, primary_key=True)
    clients_id: int = Field(foreign_key="clients.id")
    total: Decimal = Field(sa_column=Column(DECIMAL(10, 2)))
    message_whatsapp: str = Field(default=None)
    created_at: datetime = Field(sa_column=Column(TIMESTAMP, server_default=func.now())) 
 
    clients: Optional["Clients"] = Relationship(back_populates="orders")
    order_details: List["OrderDetails"] = Relationship(back_populates="order")  # Fix: Relación correcta

from sqlmodel import SQLModel, Field, Relationship, Column
from sqlalchemy import TIMESTAMP, DECIMAL, func
from typing import Optional, List
from datetime import datetime
  

class Clients(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    phone: str = Field(index=True, unique=True)  
    address: str = Field(index=True)
    created_at: datetime = Field(sa_column=Column(TIMESTAMP, server_default=func.now()))

    orders: List["Orders"] = Relationship(back_populates="clients")

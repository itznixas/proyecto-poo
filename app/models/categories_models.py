from sqlmodel import SQLModel, Field, Relationship, Column
from sqlalchemy import TIMESTAMP, func
from typing import Optional, List
from datetime import datetime

 
class Categories(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(unique=True, index=True)
    url: str = Field()
    created_at: datetime = Field(sa_column=Column(TIMESTAMP, server_default=func.now()))

    products: List["Products"] = Relationship(back_populates="category")  # 🔥 Agregado

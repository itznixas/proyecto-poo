from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List
from uuid import UUID, uuid4
from datetime import datetime

class Cart(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    session_id: UUID = Field(default_factory=uuid4, index=True, unique=True)
    quantity: int = 0
    created_at: datetime = Field(default_factory=datetime.utcnow)

    cart_items: List["CartItem"] = Relationship(back_populates="cart")
    
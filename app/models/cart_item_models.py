from sqlmodel import SQLModel, Field, Relationship
from typing import Optional
from datetime import datetime
from decimal import Decimal
from sqlalchemy import Column, DECIMAL

class CartItem(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    quantity: int
    unit_price: Decimal
    subtotal: Decimal
    created_at: datetime = Field(default_factory=datetime.utcnow)

    product_id: int = Field(foreign_key="products.id")
    cart_id: int = Field(foreign_key="cart.id")

    cart: "Cart" = Relationship(back_populates="cart_items")
    
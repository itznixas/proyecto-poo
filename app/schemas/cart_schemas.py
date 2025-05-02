from pydantic import BaseModel
from datetime import datetime
from typing import List
from decimal import Decimal
from uuid import UUID
from app.schemas.products_schemas import ProductInCartSchema



class CartCreate(BaseModel):
    id: int
    #session_id: UUID
    quantity: int
    
class CartItemBase(BaseModel):
    product_id: int
    quantity: int 


class CartItemCreate(BaseModel):
    cart_items: List[CartItemBase]


class CartUpdateSchemas(CartItemCreate):
    pass

class CartUpdateSearchSchemas(BaseModel):
    id: int
    session_id: UUID

class CartItemReadSchema(BaseModel):
    id: int
    product_id: int
    product: ProductInCartSchema  # Relación al producto
    quantity: int
    unit_price: Decimal
    subtotal: Decimal
    

    class Config:
        orm_mode = True
        json_encoders = {
            Decimal: lambda v: float(round(v, 2))
        }
 

class CartReadSchema(BaseModel):
    id: int
    session_id: UUID
    total: Decimal
    created_at: datetime 
    cart_items: List[CartItemReadSchema]

    class Config:
        orm_mode = True
        json_encoders = {
            Decimal: lambda v: float(round(v, 2))
        }
class CartItemAddSchema(BaseModel):
    product_id: int
    quantity: int

class CartAddSchema(BaseModel):
    session_id: UUID
    cart_items: List[CartItemAddSchema]


class CartItemSearchSchemas(BaseModel):
    session_id: UUID

class CartSearchSchemas(BaseModel):
    id: int
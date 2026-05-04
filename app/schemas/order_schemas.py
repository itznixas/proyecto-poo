from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from sqlmodel import Field, Column
from sqlalchemy import TIMESTAMP, DECIMAL, func
from decimal import Decimal

from app.schemas.clients_schemas import ClientSearchNameSchema

class OrderCreateSchemas(BaseModel):
    total: Decimal
    client: Optional[ClientSearchNameSchema] = None
    message_whatsapp: str

class OrderDetailCreateSchema(BaseModel):
    orders_id: int
    products_id: int
    count: int
    unit_price: Decimal
    subtotal: Decimal
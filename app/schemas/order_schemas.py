from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from sqlmodel import Field, Column
from sqlalchemy import TIMESTAMP, DECIMAL, func
from decimal import Decimal

from app.schemas.clients_schemas import ClienteSearchNameSchema

class OrderCreateSchemas(BaseModel):
    total: Decimal
    client: Optional[ClienteSearchNameSchema] = None
    message_whatsapp: str
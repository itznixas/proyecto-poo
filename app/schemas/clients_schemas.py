from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from sqlmodel import Field, Column
from sqlalchemy import TIMESTAMP, DECIMAL, func
from decimal import Decimal

class ClientCreateSchema(BaseModel):
    name: str
    phone: int
    address: str

class ClientSearchNameSchema(BaseModel):
    name: str
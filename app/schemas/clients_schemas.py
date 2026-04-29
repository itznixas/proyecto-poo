from pydantic import BaseModel
from typing import Optional

class ClientCreateSchema(BaseModel):
    name: str
    phone: int
    address: str

class ClientSearchNameSchema(BaseModel):
    id: int 
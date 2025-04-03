from pydantic import BaseModel
from datetime import datetime

class imagenCreateSchema(BaseModel):
    name: str
    section: str
    url: str
    
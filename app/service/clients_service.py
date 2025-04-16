from fastapi import HTTPException, UploadFile
from sqlmodel import Session, select
from datetime import datetime
from typing import List

from app.models.clients_models import Clients
from app.schemas.clients_schemas import ClientCreateSchema

def clients_create_service(data: ClientCreateSchema, session: Session):

    new_clients = Clients(
        name = data.name,
        phone = data.phone,
        address = data.address
    )

    session.add(new_clients)
    session.commit()
    session.refresh(new_clients)

    return new_clients
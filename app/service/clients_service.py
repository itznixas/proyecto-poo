from fastapi import HTTPException, UploadFile
from sqlmodel import Session, select
from datetime import datetime
from typing import List

from app.models.clients_models import Clients
from app.schemas.clients_schemas import ClientCreateSchema, ClientSearchNameSchema

def clients_create_service(data: ClientCreateSchema, session: Session):
    existing = session.exec(
        select(Clients).where(Clients.phone == data.phone)
    ).first()
    
    if existing:
        return existing  # ✅ reutiliza el cliente existente
    
    new_clients = Clients(
        name = data.name,
        phone = data.phone,
        address = data.address
    )

    session.add(new_clients)
    session.commit()
    session.refresh(new_clients)

    return new_clients



def search_client(client_id: ClientSearchNameSchema, session: Session):
    client = session.exec(select(Clients).where(Clients.id == client_id)).first()

    if not client:
        raise HTTPException(status_code=404, detail="cliente no encontrada")

    return client
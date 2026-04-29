from fastapi import HTTPException
from sqlmodel import Session, select
from app.models.orders_models import Orders
from app.models.clients_models import Clients
from app.schemas.order_schemas import OrderCreateSchemas

def order_create_service(data: OrderCreateSchemas, session: Session):
   if not data.client:
        raise HTTPException(status_code=400, detail="El campo client es requerido")

    
   client = session.exec(
        select(Clients).where(Clients.id == data.client.id)
    ).first()

   if not client:
      raise HTTPException(status_code=404, detail="Cliente no encontrado")

   new_order = Orders(
      clients_id=client.id,
      total=data.total,
      message_whatsapp=data.message_whatsapp
   )

   session.add(new_order)
   session.commit()
   session.refresh(new_order)
   return new_order
from fastapi import HTTPException, UploadFile
from sqlmodel import Session, select
from datetime import datetime

from app.models.orders_models import Orders
from app.schemas.order_schemas import OrderCreateSchemas




def order_create_service(data: OrderCreateSchemas, session: Session):
   new_order = Orders(
    client = data.client
    total = dtata.total
    message_whatsapp = data message_whatsapp
   )

    session.add(new_order)
    session.commit()
    session.refresh(new_order)

    return new_order
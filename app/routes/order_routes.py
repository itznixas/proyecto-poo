from fastapi import APIRouter, status, Depends, HTTPException
from app.schemas.order_schemas import OrderCreateSchemas
from sqlmodel import Session
from app.service.order_service import order_create_service
from app.database.database_connect import get_session

router = APIRouter(prefix="/order", tags=["Orders"])

@router.post("/create", status_code=status.HTTP_201_CREATED)
def create_order(data: OrderCreateSchemas, session: Session = Depends(get_session)):
    order = order_create_service(data, session)
    return {"message": "Recibido correctamente", "order_id": order.id}
from fastapi import APIRouter, status, Depends
from sqlmodel import Session
from app.schemas.order_schemas import OrderDetailCreateSchema
from app.service.order_details_service import order_detail_create_service
from app.database.database_connect import get_session

router = APIRouter(prefix="/order-details", tags=["OrderDetails"])

@router.post("/create", status_code=status.HTTP_201_CREATED)
def create_order_detail(data: OrderDetailCreateSchema, session: Session = Depends(get_session)):
    order_detail = order_detail_create_service(data, session)
    return {"message": "Detalle de orden creado correctamente", "order_detail_id": order_detail.id}
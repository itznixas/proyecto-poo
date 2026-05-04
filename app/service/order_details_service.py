from fastapi import HTTPException
from sqlmodel import Session, select
from app.models.orders_details import OrderDetails
from app.models.orders_models import Orders
from app.models.products_models import Products
from app.schemas.order_schemas import OrderDetailCreateSchema

def order_detail_create_service(data: OrderDetailCreateSchema, session: Session):
    # 1. Validar que existe la orden
    order = session.exec(
        select(Orders).where(Orders.id == data.orders_id)
    ).first()

    if not order:
        raise HTTPException(status_code=404, detail="Orden no encontrada")

    # 2. Validar que existe el producto
    product = session.exec(
        select(Products).where(Products.id == data.products_id)
    ).first()

    if not product:
        raise HTTPException(status_code=404, detail="Producto no encontrado")

    # 3. Crear el detalle de orden
    new_order_detail = OrderDetails(
        orders_id=data.orders_id,
        products_id=data.products_id,
        count=data.count,
        unit_price=data.unit_price,
        subtotal=data.subtotal
    )

    session.add(new_order_detail)
    session.commit()
    session.refresh(new_order_detail)
    return new_order_detail
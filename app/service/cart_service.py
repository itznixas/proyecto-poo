from app.database.database_connect import get_session
from app.core.logger_config import logger 
from app.schemas.cart_schemas import CartCreate, CartItemsAddSchema, CartItemSearchSchemas, CartSearchSchemas, CartUpdateSchemas
from app.models.cart_models import Cart
from app.models.products_models import Products
from app.models.cart_item_models import CartItem
from datetime import datetime
from fastapi import APIRouter, status, Depends, HTTPException, File, Form
from sqlmodel import Session, select
from typing import List

from decimal import Decimal 
from sqlalchemy.orm import selectinload

async def create_cart_service(data: CartCreate,  session: Session): 
    existing_cart = session.query(Cart).filter(Cart.session_id == data.session_id).first()
    
    if existing_cart:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Cart already exists for this session.")
     
    cart = Cart(
        session_id=data.session_id,
        quantity=data.quantity, 
        created_at=datetime.utcnow()
    ) 

    session.add(cart)
    session.commit()
    session.refresh(cart)
    
    return {
        "message": "Cart created successfully",
        "cart_id": cart.id
    }
  




async def add_items_to_cart_service(cart_id: CartSearchSchemas, data: CartItemsAddSchema, db: Session):
    cart = db.query(Cart).filter(Cart.id == cart_id).first()
    if not cart:
        raise HTTPException(status_code=404, detail=f"Cart with ID {cart_id} not found")

    total_added = Decimal("0.0")  # Usamos Decimal para precisión

    for item in data.cart_items:
        product = db.query(Products).filter(Products.id == item.product_id).first()
        if not product:
            raise HTTPException(status_code=404, detail=f"Product with ID {item.product_id} not found")

        subtotal = Decimal(item.quantity) * product.price

        existing_item = db.query(CartItem).filter(
            CartItem.cart_id == cart_id,
            CartItem.product_id == item.product_id
        ).first()

        if existing_item:
            existing_item.quantity += item.quantity
            existing_item.subtotal += subtotal
        else:
            new_item = CartItem(
                cart_id=cart_id,
                product_id=item.product_id,
                quantity=item.quantity,
                subtotal=subtotal,
                unit_price=product.price
            )
            db.add(new_item)

        total_added += subtotal

    # Actualizamos la cantidad de productos en el carrito
    cart.quantity = sum(item.quantity for item in cart.cart_items)

    db.commit()
    db.refresh(cart) 

    return {
        "message": "Items added successfully to cart",
        "cart_id": cart.id,
        "total_amount": total_added  # Calculamos el total dinámicamente
    }


def cart_get_all_service(session: Session):
    statement = select(Cart)
    response = session.exec(statement).all()
    return response

def cart_get_by_id_service(data: CartItemSearchSchemas, session: Session):
    cart = session.exec(
        select(Cart)
        .where(Cart.id == data)
        .options(selectinload(Cart.cart_items))
    ).first()
    
    if not cart:
        raise HTTPException(status_code=404, detail="Cart not found")
    
    return {
        "id": cart.id,
        "session_id": cart.session_id,
        "quantity": cart.quantity,
        "cart_items": [
    {
        "product_id": item.product_id,
        "quantity": item.quantity,
        "unit_price": item.unit_price,
        "subtotal": item.subtotal
    }
    
    for item in cart.cart_items  # ← usa el nombre real de la relación
    ]
    }

def cart_delete_sercive(cart_id: CartSearchSchemas, session: Session):
 # 1. Buscar el carrito a eliminar
    cart = session.get(Cart, cart_id)
    
    # 2. Verificar si existe
    if not cart:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Cart with id {cart_id} not found"
        )
    
    items = session.exec(select(CartItem).where(CartItem.cart_id == cart_id)).all()
    for item in items:
        session.delete(item)

    # 3. Eliminar el carrito
    session.delete(cart)
    session.commit()

    return "Eliminado"

async def cart_update_service(cart_id: CartSearchSchemas,cart_update: CartUpdateSchemas,  session: Session):

    cart = session.get(Cart, cart_id)
    if not cart:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Cart with ID {cart_id} not found"
        )
    
    items = session.exec(select(CartItem).where(CartItem.cart_id == cart_id)).all()
    for item in items:
        session.delete(item)

    total = Decimal('0.0')

    for item in cart_update.cart_items:
        product = session.query(Products).filter(Products.id == item.product_id).first()
        if not product:
            raise HTTPException(status_code=404, detail=f"Product with ID {item.product_id} not found")

        subtotal = Decimal(item.quantity) * product.price
        new_item = CartItem(
                cart_id=cart_id,
                product_id=item.product_id,
                quantity=item.quantity,
                unit_price=product.price,
                subtotal=subtotal
            )
        session.add(new_item)
        total += subtotal
     
    # 3. Actualizar totales del carrito
    cart = session.query(CartItem).get(cart_id)
    quantity = sum(item.quantity for item in cart_update.cart_items)
    total_amount = total
    
    session.commit()
    
    return {
        "message": "Cart updated successfully",
        "total_items": quantity
    }
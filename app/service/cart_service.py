from app.database.database_connect import get_session
from app.utils.logs.logger_config import logger 
from app.schemas.cart_schemas import CartCreate, CartItemsAddSchema
from app.models.cart_models import Cart
from app.models.products_models import Products
from app.models.cart_item_models import CartItem
from datetime import datetime
from fastapi import APIRouter, status, Depends, HTTPException, File, Form
from sqlmodel import Session
from typing import List

from decimal import Decimal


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
  




async def add_items_to_cart_service(cart_id: int, data: CartItemsAddSchema, db: Session):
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
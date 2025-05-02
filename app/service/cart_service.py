from app.database.database_connect import get_session
from app.core.logger_config import logger 
from app.schemas.cart_schemas import CartCreate,CartAddSchema ,CartItemSearchSchemas, CartSearchSchemas, CartUpdateSearchSchemas, CartUpdateSchemas
from app.models.cart_models import Cart
from app.models.products_models import Products
from app.models.cart_item_models import CartItem
from datetime import datetime
from fastapi import APIRouter, status, Depends, HTTPException, File, Form
from sqlmodel import Session, select
from typing import List
from sqlalchemy.exc import SQLAlchemyError
from decimal import Decimal 
from sqlalchemy.orm import selectinload
from uuid import UUID

def create_cart_service(data: CartCreate,  session: Session): 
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
  




def add_items_to_cart_service(data: CartAddSchema, db: Session):
    try:
        # Convertir UUID a string para usarlo como session_id
        session_id_str = str(data.session_id)
        
        # Verificar si existe un carrito con el session_id proporcionado
        cart = db.query(Cart).filter(Cart.session_id == session_id_str).first()
        
        # Si no existe el carrito, crearlo con el session_id proporcionado
        if not cart:
            cart = Cart(
                session_id=session_id_str,  # Usar el string, no el UUID directamente
                quantity=0,
                # Otros campos necesarios que puedas tener en tu modelo Cart
            )
            db.add(cart)
            db.flush()  # Para obtener el ID generado
            logger.info(f"✅ Carrito creado con session_id: {session_id_str}, ID interno: {cart.id}")
        
        total_added = Decimal("0.0")
        
        # Procesar todos los items del carrito
        for item in data.cart_items:
            product = db.query(Products).filter(Products.id == item.product_id).first()
            if not product:
                raise HTTPException(status_code=404, detail=f"Product with ID {item.product_id} not found")
            
            subtotal = Decimal(str(item.quantity)) * product.price
            
            existing_item = db.query(CartItem).filter(
                CartItem.cart_id == cart.id,
                CartItem.product_id == item.product_id
            ).first()
            
            if existing_item:
                existing_item.quantity += item.quantity
                existing_item.subtotal += subtotal
            else:
                new_item = CartItem(
                    cart_id=cart.id,
                    product_id=item.product_id,
                    quantity=item.quantity,
                    subtotal=subtotal,
                    unit_price=product.price
                )
                db.add(new_item)
            
            total_added += subtotal
        
        # Recalcular cantidad total en el carrito (fuera del bucle for)
        cart_items = db.query(CartItem).filter(CartItem.cart_id == cart.id).all()
        cart.quantity = sum(item.quantity for item in cart_items)
        
        db.commit()
        db.refresh(cart)
        
        return {
            "message": "Items added successfully to cart",
            "cart_id": cart.id,
            "session_id": cart.session_id,
            "total_amount": float(total_added)
        }
    
    except SQLAlchemyError as e:
        db.rollback()
        logger.error(f"🛑 Error en la base de datos al manejar el carrito: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Error al procesar el carrito en la base de datos."
        )
    
    except Exception as e:
        db.rollback()
        logger.exception(f"💥 Error inesperado al procesar el carrito: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Ocurrió un error inesperado al procesar el carrito."
        )

def cart_get_all_service(session: Session):
    statement = select(Cart)
    response = session.exec(statement).all()
    return response




def cart_get_by_id_service(cart_id: UUID, session: Session):
    # Convertimos el UUID a string para buscarlo como session_id
    session_id_str = str(cart_id)
    
    cart = session.exec(
        select(Cart)
        .where(Cart.session_id == session_id_str)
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
            for item in cart.cart_items
        ]
    }


def cart_delete_sercive(cart_id: str, session: Session):
    try:# 1. Buscar el carrito a eliminar
        session_id_str = str(cart_id)
        cart = session.query(Cart).filter(Cart.session_id == session_id_str).first()
        
        # 2. Verificar si existe
        if not cart:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Cart with id {cart_id} not found"
            )
        
        items = session.exec(select(CartItem).where(CartItem.cart_id == cart.id)).all()
        for item in items:
            session.delete(item)

        # 3. Eliminar el carrito
        session.delete(cart)
        session.commit()

        return "Eliminado"

    except SQLAlchemyError as e:
        session.rollback()
        logger.error(f"🛑 Error en la base de datos al actualizar el carrito: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Error al actualizar el carrito en la base de datos."
        )
        
    except Exception as e:
        session.rollback()
        logger.exception(f"💥 Error inesperado al actualizar el carrito: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Ocurrió un error inesperado al actualizar el carrito."
        )

def cart_update_service(cart_id: str, cart_update: CartUpdateSchemas, session: Session):
    try:
        # El cart_id ahora es directamente un string, no es necesario acceder a session_id
        session_id_str = cart_id
        
        # Verificar si existe un carrito con el session_id proporcionado
        cart = session.query(Cart).filter(Cart.session_id == session_id_str).first()
        
        if not cart:
            raise HTTPException(status_code=404, detail="Cart not found")
        
        # Eliminar los items existentes del carrito
        items = session.query(CartItem).filter(CartItem.cart_id == cart.id).all()
        for item in items:
            session.delete(item)
        
        total = Decimal('0.0')
        
        # Agregar los nuevos items al carrito
        for item in cart_update.cart_items:
            product = session.query(Products).filter(Products.id == item.product_id).first()
            if not product:
                raise HTTPException(status_code=404, detail=f"Product with ID {item.product_id} not found")
            
            subtotal = Decimal(str(item.quantity)) * product.price
            new_item = CartItem(
                cart_id=cart.id,
                product_id=item.product_id,
                quantity=item.quantity,
                unit_price=product.price,
                subtotal=subtotal
            )
            session.add(new_item)
            total += subtotal
        
        # Actualizar totales del carrito
        cart.quantity = sum(item.quantity for item in cart_update.cart_items)
        # Si tienes un campo para el total en el modelo Cart, actualizarlo:
        # cart.total_amount = total
        
        session.commit()
        
        return {
            "message": "Cart updated successfully",
            "cart_id": cart.id,
            "session_id": cart.session_id,
            "total_items": cart.quantity,
            "total_amount": float(total)
        }
        
    except SQLAlchemyError as e:
        session.rollback()
        logger.error(f"🛑 Error en la base de datos al actualizar el carrito: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Error al actualizar el carrito en la base de datos."
        )
        
    except Exception as e:
        session.rollback()
        logger.exception(f"💥 Error inesperado al actualizar el carrito: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Ocurrió un error inesperado al actualizar el carrito."
        )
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



def get_or_create_cart(session_id: str, db: Session) -> Cart:
    cart = db.query(Cart).filter(Cart.session_id == session_id).first()
    if not cart:
        cart = Cart(
            session_id=session_id,
            quantity=0,
            created_at=datetime.utcnow()
        )
        db.add(cart)
        db.commit()
        db.refresh(cart)
        logger.info(f"🆕 Carrito creado con session_id: {session_id}, ID interno: {cart.id}")
    else:
        logger.info(f"♻️ Carrito ya existente recuperado con session_id: {session_id}, ID interno: {cart.id}")
    return cart


def create_cart_service(data: CartAddSchema, session: Session): 
    try:
        session_id_str = str(data.session_id)
        cart = get_or_create_cart(session_id_str, session)
        logger.info(f"✅ Servicio de creación de carrito completado: session_id={session_id_str}, cart_id={cart.id}")
        return {
            "message": "Cart is ready",
            "cart_id": cart.id,
            "session_id": cart.session_id
        }
    except SQLAlchemyError as e:
        session.rollback()
        logger.error(f"🛑 Error en la base de datos al crear carrito: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Error al procesar el carrito en la base de datos."
        )
    
    except Exception as e:
        session.rollback()
        logger.exception(f"💥 Error inesperado al crear carrito: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Ocurrió un error inesperado al procesar el carrito."
        )

def add_items_to_cart_service(data: CartAddSchema, db: Session):
    try:
        session_id_str = str(data.session_id)
        cart = get_or_create_cart(session_id_str, db)
        
        total_added = Decimal("0.0")
        
        for item in data.cart_items:
            product = db.query(Products).filter(Products.id == item.product_id).first()
            if not product:
                logger.warning(f"❌ Producto con ID {item.product_id} no encontrado para session_id {session_id_str}")
                raise HTTPException(status_code=404, detail=f"Product with ID {item.product_id} not found")
            
            subtotal = Decimal(str(item.quantity)) * product.price
            
            existing_item = db.query(CartItem).filter(
                CartItem.cart_id == cart.id,
                CartItem.product_id == item.product_id
            ).first()
            
            if existing_item:
                existing_item.quantity += item.quantity
                existing_item.subtotal += subtotal
                logger.info(f"🔄 Producto actualizado en carrito: product_id={item.product_id}, quantity={existing_item.quantity}")
            else:
                new_item = CartItem(
                    cart_id=cart.id,
                    product_id=item.product_id,
                    quantity=item.quantity,
                    subtotal=subtotal,
                    unit_price=product.price
                )
                db.add(new_item)
                logger.info(f"➕ Producto agregado al carrito: product_id={item.product_id}, quantity={item.quantity}")
            
            total_added += subtotal
        
        # Recalcular cantidad total
        cart_items = db.query(CartItem).filter(CartItem.cart_id == cart.id).all()
        cart.quantity = sum(item.quantity for item in cart_items)
        
        db.commit()
        db.refresh(cart)
        
        logger.info(f"✅ Items agregados exitosamente al carrito: session_id={session_id_str}, total_items={cart.quantity}, total_amount={total_added}")
        
        return {
            "message": "Items added successfully to cart",
            "cart_id": cart.id,
            "session_id": cart.session_id,
            "total_amount": float(total_added)
        }
    
    except SQLAlchemyError as e:
        db.rollback()
        logger.error(f"🛑 Error en la base de datos al agregar items al carrito: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Error al procesar el carrito en la base de datos."
        )
    
    except Exception as e:
        db.rollback()
        logger.exception(f"💥 Error inesperado al agregar items al carrito: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Ocurrió un error inesperado al procesar el carrito."
        )

def cart_get_all_service(session: Session):
    try:
        logger.info("📦 Iniciando obtención de todos los carritos...")

        statement = select(Cart)
        response = session.exec(statement).all()

        logger.info(f"✅ Se obtuvieron {len(response)} carritos de la base de datos.")
        return response

    except SQLAlchemyError as e:
        session.rollback()
        logger.error(f"🛑 Error al obtener todos los carritos desde la base de datos: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Error al obtener el carrito en la base de datos."
        )
    except Exception as e:
        session.rollback()
        logger.exception(f"💥 Error inesperado al obtener todos los carritos: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Ocurrió un error inesperado al procesar el carrito."
        )



def cart_get_by_id_service(cart_id: UUID, session: Session):
    try:
        session_id_str = str(cart_id)
        logger.info(f"🔍 Buscando carrito con session_id: {session_id_str}")

        cart = session.exec(
            select(Cart)
            .where(Cart.session_id == session_id_str)
            .options(selectinload(Cart.cart_items))
        ).first()
        
        if not cart:
            logger.warning(f"❌ Carrito no encontrado para session_id: {session_id_str}")
            raise HTTPException(status_code=404, detail="Cart not found")
        
        logger.info(f"✅ Carrito encontrado con ID: {cart.id}, contiene {len(cart.cart_items)} productos")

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

    except SQLAlchemyError as e:
        session.rollback()
        logger.error(f"🛑 Error de base de datos al buscar carrito por ID: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Error al buscar el carrito en la base de datos."
        )
    except Exception as e:
        session.rollback()
        logger.exception(f"💥 Error inesperado al buscar el carrito: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Ocurrió un error inesperado al buscar el carrito."
        )


def cart_delete_service(cart_id: str, session: Session):
    try:
        session_id_str = str(cart_id)
        logger.info(f"🗑️ Intentando eliminar carrito con session_id: {session_id_str}")
        
        cart = session.query(Cart).filter(Cart.session_id == session_id_str).first()
        
        if not cart:
            logger.warning(f"❌ Carrito no encontrado para session_id: {session_id_str}")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Cart with id {cart_id} not found"
            )
        
        # 3. Eliminar todos los items del carrito
        items = session.exec(select(CartItem).where(CartItem.cart_id == cart.id)).all()
        for item in items:
            session.delete(item)
        logger.info(f"🧹 Se eliminaron {len(items)} productos del carrito con ID interno: {cart.id}")
        
        # 4. Eliminar el carrito
        session.delete(cart)
        session.commit()
        logger.info(f"✅ Carrito con session_id: {session_id_str} eliminado correctamente")

        return " Carrito con session_id: {session_id_str} Eliminado"

    except SQLAlchemyError as e:
        session.rollback()
        logger.error(f"🛑 Error en la base de datos al eliminar el carrito: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Error al eliminar el carrito en la base de datos."
        )
        
    except Exception as e:
        session.rollback()
        logger.exception(f"💥 Error inesperado al eliminar el carrito: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Ocurrió un error inesperado al eliminar el carrito."
        )

def cart_update_service(cart_id: str, cart_update: CartUpdateSchemas, session: Session):
    try:
        session_id_str = cart_id
        logger.info(f"🔄 Iniciando actualización del carrito con session_id: {session_id_str}")
        
        # Buscar carrito
        cart = session.query(Cart).filter(Cart.session_id == session_id_str).first()
        
        if not cart:
            logger.warning(f"❌ Carrito no encontrado para session_id: {session_id_str}")
            raise HTTPException(status_code=404, detail="Cart not found")
        
        # Eliminar items actuales
        items = session.query(CartItem).filter(CartItem.cart_id == cart.id).all()
        logger.info(f"🧹 Eliminando {len(items)} items del carrito con ID interno: {cart.id}")
        for item in items:
            session.delete(item)
        
        total = Decimal('0.0')
        
        # Agregar nuevos items
        for item in cart_update.cart_items:
            product = session.query(Products).filter(Products.id == item.product_id).first()
            if not product:
                logger.error(f"💥 Producto con ID {item.product_id} no encontrado")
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
            logger.info(f"➕ Producto agregado al carrito: ID {item.product_id}, Cantidad {item.quantity}, Subtotal {subtotal}")
            total += subtotal
        
        # Actualizar cantidad total
        cart.quantity = sum(item.quantity for item in cart_update.cart_items)
        logger.info(f"📝 Carrito actualizado: Total items: {cart.quantity}, Monto total: {total}")
        
        session.commit()
        logger.info(f"✅ Carrito con session_id: {session_id_str} actualizado exitosamente")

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

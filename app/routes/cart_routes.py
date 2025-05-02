from app.database.database_connect import get_session
from app.schemas.cart_schemas import CartCreate,CartAddSchema , CartItemSearchSchemas, CartSearchSchemas, CartUpdateSchemas
from app.service.cart_service import create_cart_service, add_items_to_cart_service, cart_get_all_service, cart_get_by_id_service, cart_delete_sercive, cart_update_service
from app.utils.docs.cart_docs import create_cart_docs, add_to_cart_docs
from app.core.logger_config import logger 
from fastapi import APIRouter, status, Depends, HTTPException, File, Form, Path
from sqlmodel import Session
from typing import List
from uuid import UUID



router = APIRouter(prefix="/cart", tags=["Cart"])  


#Cambiar la ruta a (/) cuando se realice las pruebas con el front
@router.post("/items", status_code=status.HTTP_200_OK, **create_cart_docs())
def add_items_to_cart(
    data: CartAddSchema,
    session: Session = Depends(get_session)
):
    try:
        response = add_items_to_cart_service(data, session)
        logger.info(f"✅ Se agregaron items al carrito: {response}")
        return response 
    except Exception as e:
        logger.exception("💥 Error al agregar items al carrito")
        raise HTTPException(status_code=500, detail="Error interno al agregar items al carrito")


@router.post("/create",status_code=status.HTTP_200_OK,  **add_to_cart_docs())
def create_cart(data: CartCreate, session: Session = Depends(get_session)): 
    try:
        cart =  create_cart_service(data, session)
        logger.info(f"✅ Carrito creado exitosamente: {cart}")
        return cart 
    except Exception as e:
        logger.exception("💥 Error al crear carrito")
        raise HTTPException(status_code=500, detail="Error interno al crear el Categoria")




@router.get("/carts", status_code=status.HTTP_200_OK)
def cart_get_all(session: Session = Depends(get_session)):
    response = cart_get_all_service(session)
    return response

@router.get("/{cart_id}", status_code=status.HTTP_200_OK)
def get_cart_by_id(cart_id: UUID, session: Session = Depends(get_session)):
    try:
        response = cart_get_by_id_service(cart_id, session)
        return response
    except Exception as e:
        logger.exception(f"💥 Error al consultar producto con ID ")
        raise  HTTPException(status_code=500, detail="Error interno consultar producto")



@router.put("/{cart_id}", status_code=status.HTTP_200_OK)
async def replace_cart_items(
    cart_id: str,
    data: CartUpdateSchemas,
    session: Session = Depends(get_session)
):
    return  cart_update_service(cart_id, data, session)

@router.delete("/{cart_id}")
def delete_cart(cart_id: UUID, session: Session = Depends(get_session)):
    try:
        response = cart_delete_sercive(cart_id, session)
        return response
    except Exception as e:
        logger.exception(f"💥 Error al consultar producto con ID ")
        raise  HTTPException(status_code=500, detail="Error interno consultar producto")

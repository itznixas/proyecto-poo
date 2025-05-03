from app.database.database_connect import get_session
from app.schemas.cart_schemas import CartCreate,CartAddSchema , CartItemSearchSchemas, CartSearchSchemas, CartUpdateSchemas
from app.service.cart_service import create_cart_service, add_items_to_cart_service, cart_get_all_service, cart_get_by_id_service, cart_delete_service, cart_update_service
from app.utils.docs.cart_docs import update_cart_docs, create_cart_docs, add_to_cart_docs, get_all_carts_docs, get_cart_by_id_docs, delete_cart_docs
from app.core.logger_config import logger 
from fastapi import APIRouter, status, Depends, HTTPException, File, Form, Path
from sqlmodel import Session
from typing import List
from uuid import UUID
from app.utils.response_handler import ResponseHandler



router = APIRouter(prefix="/cart", tags=["Cart"])  


#Cambiar la ruta a (/) cuando se realice las pruebas con el front
@router.post("/add", status_code=status.HTTP_200_OK,**add_to_cart_docs()    )
def add_items_to_cart(
    item: CartAddSchema,
    session: Session = Depends(get_session)
):
        
        return ResponseHandler.success (
            message="Carrito de compras creado o productos agregados",
            data = add_items_to_cart_service(item, session)
        )


@router.post("/create",status_code=status.HTTP_200_OK,  **create_cart_docs())
def create_cart(data: CartCreate, session: Session = Depends(get_session)): 

        cart =  create_cart_service(data, session)

        return  ResponseHandler.success (
            message="Carrito de compras creado",
            data = cart
        ) 




@router.get("/carts", status_code=status.HTTP_200_OK, **get_all_carts_docs())
def cart_get_all(session: Session = Depends(get_session)):
    response = cart_get_all_service(session)
    return ResponseHandler.success (
            message="Obtneidos todos los carritos",
            data = response
        )

@router.get("/{cart_id}", status_code=status.HTTP_200_OK, **get_cart_by_id_docs())
def get_cart_by_id(cart_id: UUID, session: Session = Depends(get_session)):
        response = cart_get_by_id_service(cart_id, session)
        return ResponseHandler.success (
            message="Carrito de compras creado o productos agregados",
            data = response
        )



@router.put("/{cart_id}", status_code=status.HTTP_200_OK, **update_cart_docs())
def replace_cart_items(
    cart_id: str,
    data: CartUpdateSchemas,
    session: Session = Depends(get_session)
):
    response =  cart_update_service(cart_id, data, session)
    return ResponseHandler.success (
            message="Se replazo exitosamente los productos seleccionados",
            data = response
        )

@router.delete("/{cart_id}", **delete_cart_docs())
def delete_cart(cart_id: str, session: Session = Depends(get_session)):
        response = cart_delete_service(cart_id, session)
        return ResponseHandler.success (
            message="Se elimino el carrito",
            data = response
        )

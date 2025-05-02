from fastapi import APIRouter, status, Depends, HTTPException, UploadFile, File, Form
from sqlmodel import Session
from typing import List
from app.database.database_connect import get_session
from app.utils.docs.products_docs import generate_product_doc, get_product_by_id_docs, get_all_products_docs
from app.service.products_service import products_create_service, product_get_by_id_service
from app.schemas.products_schemas import ProductsCreatedSchemas, ProductsGetAllSchemas, ProductResponseSchemas
from app.service.products_service import products_get_all_service
from app.core.logger_config import logger 
from app.utils.response_handler import ResponseHandler


router = APIRouter(prefix="/product", tags=["Products"])  



 
@router.post(
    "/create", status_code=status.HTTP_201_CREATED,
    **generate_product_doc(
        summary="Crear un nuevo producto",
        description="Este endpoint permite crear un producto enviando datos por formulario junto con una imagen."
    )
)
async def create_products(
    name: str = Form(...),
    description: str = Form(...),
    price: float = Form(...),
    id_categories: int = Form(...),
    file: UploadFile = File(...),
    session: Session = Depends(get_session)
):
  
        product_data = ProductsCreatedSchemas(
            name=name,
            description=description,
            price=price,
            id_categories=id_categories
        )
        new_product = products_create_service(product_data, file, session)
        return ResponseHandler.success (
            message="Producto creado correctamente",
            data = ProductResponseSchemas.from_orm(new_product)
        )



@router.get(
    "/products", status_code=status.HTTP_200_OK,
    response_model=List[ProductsGetAllSchemas],
    **get_all_products_docs()
)
def product_get_all(session: Session = Depends(get_session)):
        return ResponseHandler.success (
            message="Listado todos los productos",
            data = products_get_all_service(session) 
        )

    

@router.get(
    "/products/{product_id}", status_code=status.HTTP_200_OK,
    response_model=ProductsGetAllSchemas,
    **get_product_by_id_docs()
)
def get_product_by_id(product_id: int, session: Session = Depends(get_session)):

    return ResponseHandler.success (
            message="Listado por producto por id correctamente",
            data = product_get_by_id_service(product_id, session)
        )



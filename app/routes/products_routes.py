from fastapi import APIRouter, status, Depends, HTTPException, UploadFile, File, Form
from sqlmodel import Session
from typing import List
from app.database.database_connect import get_session
from app.utils.docs.products_docs import generate_product_doc, get_product_by_id_docs, get_all_products_docs
from app.service.products_service import products_create_service, product_get_by_id_service
from app.schemas.products_schemas import ProductsCreatedSchemas, ProductsGetAllSchemas
from app.service.products_service import products_get_all_service
from app.core.logger_config import logger 
from app.utils.response_handler import ResponseHandler


router = APIRouter(prefix="/product", tags=["Products"])  



 
@router.post(
    "/create", status_code=status.HTTP_200_OK,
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
    logger.info(f"📦 Iniciando creación de producto: {name}")
    try:
        logger.info(f"✅ Producto creado exitosamente: ID={name}")
        logger.info(f"📎 Archivo recibido: {file.filename}")
        product_data = ProductsCreatedSchemas(
            name=name,
            description=description,
            price=price,
            id_categories=id_categories
        )
        new_product = await products_create_service(product_data, file, session)
        logger.info(f"✅ Producto creado exitosamente: {new_product}")
        return ResponseHandler.success (
            new_product,
            message="Producto creado correctamente"
        )
    except HTTPException as e:
        logger.warning(f"⚠️ Error controlado al crear producto: {e.detail}")
        raise e
    except Exception as e:
        logger.exception("💥 Error inesperado al crear producto")
        raise HTTPException(status_code=500, detail="Error interno del servidor")


@router.get(
    "/products", status_code=status.HTTP_200_OK,
    response_model=List[ProductsGetAllSchemas],
    **get_all_products_docs()
)
def product_get_all(session: Session = Depends(get_session)):
    try:
        logger.info(f"✅ Listado completos de productos")
        return products_get_all_service(session) 
    except Exception as e:
        logger.exception("💥 Error de listar productos")
        raise HTTPException(status_code=500, detail="Error de listar productos")

    

@router.get(
    "/products/{product_id}", status_code=status.HTTP_200_OK,
    response_model=ProductsGetAllSchemas,
    **get_product_by_id_docs()
)
def get_product_by_id(product_id: int, session: Session = Depends(get_session)):
    try:
        product = product_get_by_id_service(product_id, session)
        logger.info(f"🔍 Consultando producto con ID: {product_id}")

        if not product:
            logger.warning(f"⚠️ Producto con ID {product_id} no encontrado.")
            raise HTTPException(status_code=404, detail="Producto no encontrado")

        logger.info(f"✅ Producto encontrado: {product.name}")
        return product

    except Exception as e:
        logger.exception(f"💥 Error al consultar producto con ID {product_id}")
        raise  HTTPException(status_code=500, detail="Error interno consultar producto")

from fastapi import HTTPException, UploadFile
from sqlmodel import Session, select
from datetime import datetime, timezone
from sqlalchemy.exc import SQLAlchemyError

from app.models.products_models import Products
from app.models.categories_models import Categories
from app.service.upload_imagen_service import upload_file_cloud
from app.schemas.products_schemas import ProductsCreatedSchemas, ProductsGetAllSchemas, ProductSearchSchemas, ProductResponseSchemas, ProductValidatorSchema
from app.schemas.categories_schemas import CategoriesSearchSchemas
from app.service.categories_service import get_category_or_404
from app.core.logger_config import logger 


def _validate_unique_name(data: ProductValidatorSchema, session: Session):
    existing_name = session.execute(select(Products).where(Products.name == data.name)
    ).scalar_one_or_none()

    if existing_name:
	    raise HTTPException(
            status_code=400,
            detail=f"Ya existe un producto con el nombre '{name}'"
        )

def _upload_image(file: UploadFile) -> str:
    try:
        url = upload_file_cloud(file)
        logger.info(f"Imagen subida correctamente: {url}")
        return url
    except Exception as e:
        logger.error(f"Error al subir imagen: {e}")
        raise HTTPException(
            status_code=500,
            detail="Error al subir la imagen. Intenta de nuevo."
        )

def products_create_service(data: ProductsCreatedSchemas, file: UploadFile, session: Session):
    if not file:
        logger.warning("Intento de crear producto sin imagen")
        raise HTTPException(
            status_code=400,
            detail="El archivo de imagen es requerido"
        )

    _validate_unique_name(data, session)

    image_url = _upload_image(file)

    get_category_or_404(data.id_categories, session)

    try:
        new_product = Products(
            name=data.name,
            description=data.description,
            price=data.price,
            category_id=data.id_categories,
            url=image_url,
            created_at=datetime.now(timezone.utc),
        )

        session.add(new_product)
        session.commit()
        session.refresh(new_product)

        logger.info(f"Producto creado: ID {new_product.id} - {new_product.name}")
        return new_product

    except SQLAlchemyError as e:
        session.rollback()
        logger.error(f"Error de BD al crear producto: {e}")
        raise HTTPException(
            status_code=500,
            detail="Error al guardar el producto. Intenta de nuevo."
        )


def product_get_by_id_service(product_id: int, session: Session) -> Products:
    try:
        product = session.exec(
            select(Products).where(Products.id == product_id)
        ).first()
    except SQLAlchemyError as e:
        logger.error(f"Error de BD al buscar producto ID {product_id}: {e}")
        raise HTTPException(status_code=500, detail="Error al consultar la base de datos")

    if not product:
        logger.warning(f"Producto no encontrado: ID {product_id}")
        raise HTTPException(status_code=404, detail="Producto no encontrado")

    logger.info(f"Producto obtenido: ID {product.id} - {product.name}")
    return product


def products_get_all_service(session: Session) -> list[Products]:
    try:
        products = session.exec(select(Products)).all()
        logger.info(f"Productos obtenidos: {len(products)} registros")
        return products

    except SQLAlchemyError as e:
        logger.error(f"Error de BD al listar productos: {e}")
        raise HTTPException(
            status_code=500,
            detail="Error al consultar los productos"
        )



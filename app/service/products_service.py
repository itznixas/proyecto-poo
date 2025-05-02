from fastapi import HTTPException, UploadFile
from sqlmodel import Session, select
from datetime import datetime
from sqlalchemy.exc import SQLAlchemyError

from app.models.products_models import Products
from app.models.categories_models import Categories
from app.service.upload_imagen_service import upload_file_cloud
from app.schemas.products_schemas import ProductsCreatedSchemas, ProductsGetAllSchemas, ProductSearchSchemas, ProductResponseSchemas, ProductValidatorSchema
from app.schemas.categories_schemas import CategoriesSearchSchemas
from app.core.logger_config import logger 


def validate_name(data: ProductValidatorSchema, session: Session):
    existing_name = session.execute(
        select(Products).where(Products.name == data.name)
    ).scalar_one_or_none()

    if existing_name:
        raise HTTPException(status_code=400, detail="the name already this registred")

    

def products_create_service(data: ProductsCreatedSchemas, file: UploadFile, session: Session):
    validate_name(data, session)
    
    if not file:
        logger.warning("⚠️ No se recibió archivo de imagen")
        raise HTTPException(status_code=400, detail="El archivo de imagen es requerido")


    try:
        image_url = upload_file_cloud(file)  # Subimos la imagen
        logger.info(f"📎 Imagen subida correctamente: {image_url}")
    except Exception as e:
        logger.error(f"💥 Error al subir la imagen: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error al subir la imagen: {str(e)}")


    try:
        category = search_category(data.id_categories, session)
        if not category:
            logger.warning(f"⚠️ Categoría no encontrada con ID: {data.id_categories}")
            raise HTTPException(status_code=404, detail="Categoría no encontrada")
    except Exception as e:
        logger.error(f"💥 Error al buscar la categoría: {str(e)}")
        raise HTTPException(status_code=500, detail="Error al buscar la categoría")


    try:
        new_product = Products(
            name = data.name,
            description = data.description, 
            price = data.price,
            category_id = data.id_categories,
            url = image_url,
            created_at = datetime.utcnow()

        )

        session.add(new_product)
        session.commit()
        session.refresh(new_product)
        logger.info(f"✅ Producto creado exitosamente: {new_product}")
        return new_product

    except SQLAlchemyError as e:
        session.rollback()
        logger.error(f"Error de base de datos al crear producto: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Error al guardar el producto en la base de datos"
        ) 
    except Exception as e:
        logger.exception(f"💥 Error inesperado al crear el producto: {str(e)}")
        raise HTTPException(status_code=500, detail="Error inesperado al crear el producto")



def search_category(category_id: CategoriesSearchSchemas, session: Session):
    category = session.exec(select(Categories).where(Categories.id == category_id)).first()

    if not category:
        logger.error(f"Producto no encontrado")
        raise HTTPException(status_code=404, detail="Categoría no encontrada")

    return category


def product_get_by_id_service(product_id: int, session: Session):
    try:
        product = session.exec(select(Products).where(Products.id == product_id)).first()

        if not product:
            logger.warning(f"⚠️ Producto no encontrado con ID {product_id}")
            raise HTTPException(status_code=404, detail="Producto no encontrado")

        logger.info(f"✅ Producto obtenido exitosamente: ID {product.id} - {product.name}")
        return product

    except Exception as e:
        logger.exception(f"💥 Error inesperado al obtener el producto con ID {product_id}: {str(e)}")
        raise HTTPException(status_code=500, detail="Error al obtener el producto")



def products_get_all_service(session: Session):
    try:
        statement = select(Products)
        response = session.exec(statement).all()

        if not response:
            logger.warning("📭 No se encontraron productos registrados en la base de datos.")
            raise HTTPException(
                status_code=404,
                detail="No hay productos disponibles."
            )

        logger.info(f"📦 Se encontraron {len(response)} productos.")
        return response

    except SQLAlchemyError as e:
        logger.error(f"🛑 Error en la base de datos al consultar productos: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Error al consultar los productos en la base de datos."
        )

    except Exception as e:
        logger.exception(f"💥 Error inesperado al obtener productos: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Ocurrió un error inesperado al listar los productos."
        )



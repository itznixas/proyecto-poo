from fastapi import HTTPException, UploadFile
from sqlmodel import Session, select
from datetime import datetime
from typing import List

from app.models.categories_models import Categories
from app.schemas.categories_schemas import CategoriesCreatedSchemas, CategoriesGetAllSchemas, CategoriesNameValidateSchemas
from app.core.logger_config import logger 

def categories_create_service(data: CategoriesCreatedSchemas, session: Session):
    validate_name(data, session)
    try:

        new_categories = Categories(  
            name=data.name,
            created_at=datetime.utcnow()
        )

        session.add(new_categories)
        session.commit()
        session.refresh(new_categories)
        logger.info(f"✅ Producto creado exitosamente: {new_categories}")
        return new_categories
    
    except SQLAlchemyError as e:
        session.rollback()
        logger.error(f"Error de base de datos al crear categoria: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Error al guardar el categoria en la base de datos"
        ) 
    except Exception as e:
        logger.exception(f"💥 Error inesperado al crear el categoria: {str(e)}")
        raise HTTPException(status_code=500, detail="Error inesperado al crear el categoria")


def validate_name(data: CategoriesNameValidateSchemas, session: Session):
    existing_name = session.execute(
        select(Categories).where(Categories.name == data.name)
    ).scalar_one_or_none()

    if existing_name:
        logger.error(f"Categoria ya registrada")
        raise HTTPException(status_code=400, detail="the name already this registred")


def categories_get_all_service( session: Session) -> List[CategoriesGetAllSchemas]:
    try:
        query = select(Categories.id, Categories.name)
        response = session.exec(query).all()
        result = [CategoriesGetAllSchemas(id=category.id, name=category.name) for category in response]
        
        if not result:
            logger.warning("📭 No se encontraron categorias registrados en la base de datos.")
            raise HTTPException(
                status_code=404,
                detail="No hay categorias disponibles."
            )
  
    
        logger.info(f"📦 Se encontraron {len(result)} categorias.")
        return result

    except SQLAlchemyError as e:
        logger.error(f"🛑 Error en la base de datos al consultar categorias: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Error al consultar los categorias en la base de datos."
        )

    except Exception as e:
        logger.exception(f"💥 Error inesperado al obtener categorias: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Ocurrió un error inesperado al listar los categorias."
        )
from fastapi import HTTPException, UploadFile
from sqlmodel import Session, select
from datetime import datetime, timezone
from typing import List
from sqlalchemy.exc import SQLAlchemyError

from app.models.categories_models import Categories
from app.schemas.categories_schemas import CategoriesCreatedSchemas, CategoriesGetAllSchemas, CategoriesNameValidateSchemas
from app.core.logger_config import logger 


def _validate_name(data: CategoriesNameValidateSchemas, session: Session):
    existing_name = session.execute(
        select(Categories).where(Categories.name == data.name)
    ).scalar_one_or_none()

    if existing_name:
        logger.error(f"Categoria ya registrada")
        raise HTTPException(status_code=400, detail="the name already this registred")


def categories_get_all_service( session: Session) -> List[CategoriesGetAllSchemas]:
    try:
        categories = session.exec(select(Categories)).all()
        logger.info(f"📦 Se encontraron {len(categories)} categorias.")
        return categories

    except SQLAlchemyError as e:
        logger.error(f"🛑 Error en la base de datos al consultar categorias: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Error al consultar los categorias en la base de datos."
        )

def get_category_or_404(category_id: int, session: Session) -> Categories:

    category = session.exec(
        select(Categories).where(Categories.id == category_id)
    ).first()

    if not category:
        logger.warning(f"Categoría no encontrada: ID {category_id}")
        raise HTTPException(status_code=404, detail="Categoría no encontrada")

    return category


def categories_create_service(data: CategoriesCreatedSchemas, session: Session):
    _validate_name(data, session)
    try:
        new_category = Categories(  
            name=data.name,
            created_at=datetime.now(timezone.utc)
        )
        session.add(new_category)
        session.commit()
        session.refresh(new_category)
        logger.info(f"Categoría creada: ID {new_category.id} - {new_category.name}")
        return new_category
    
    except SQLAlchemyError as e:
        session.rollback()
        logger.error(f"Error de base de datos al crear categoria: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Error al guardar el categoria en la base de datos"
        ) 
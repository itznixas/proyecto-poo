from fastapi import HTTPException, UploadFile
from sqlmodel import Session, select
from datetime import datetime
from typing import List

from app.models.categories_models import Categories
from app.schemas.categories_schemas import CategoriesCreatedSchemas, CategoriesGetAllSchemas, CategoriesNameValidateSchemas
from app.core.logger_config import logger 

def categories_create_service(data: CategoriesCreatedSchemas, session: Session):
    validate_name(data, session)

    new_categories = Categories(  
        name=data.name,
        created_at=datetime.utcnow()
    )

    session.add(new_categories)
    session.commit()
    session.refresh(new_categories)

    return new_categories

def validate_name(data: CategoriesNameValidateSchemas, session: Session):
    existing_name = session.execute(
        select(Categories).where(Categories.name == data.name)
    ).scalar_one_or_none()

    if existing_name:
        raise HTTPException(status_code=400, detail="the name already this registred")


def categories_get_all_service( session: Session) -> List[CategoriesGetAllSchemas]:

    query = select(Categories.id, Categories.name)
    results = session.exec(query).all()
    return [CategoriesGetAllSchemas(id=category.id, name=category.name) for category in results]

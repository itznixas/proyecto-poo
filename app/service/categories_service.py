from fastapi import HTTPException, UploadFile
from sqlmodel import Session
from datetime import datetime

from app.models.categories_models import Categories
from app.schemas.categories_schemas import CategoriesCreatedSchemas


def categories_create_service(name_categories: CategoriesCreatedSchemas, session: Session):

  
    new_categories = Categories(  
        name=name_categories.name,
        created_at=datetime.utcnow()
    )

    session.add(new_categories)
    session.commit()
    session.refresh(new_categories)

    return new_categories


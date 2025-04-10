from sqlmodel import Session, select
from fastapi import HTTPException
from app.models.categories_models import Categories
from app.schemas.categories_schemas import CategoriesNameValidateSchemas



def validate_name(data: CategoriesNameValidateSchemas, session: Session):
    existing_name = session.execute(
        select(Categories).where(Categories.name == data.name)
    ).scalar_one_or_none()

    if existing_name:
        raise HTTPException(status_code=400, detail="the name already this registred")
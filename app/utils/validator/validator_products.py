from sqlmodel import Session, select
from fastapi import HTTPException
from app.models.products_models import Products
from app.schemas.products_schemas import ProductValidatorSchema

def validate_name(data: ProductValidatorSchema, session: Session):
    existing_name = session.execute(
        select(Products).where(Products.name == data.name)
    ).scalar_one_or_none()

    if existing_name:
        raise HTTPException(status_code=400, detail="the name already this registred")

    
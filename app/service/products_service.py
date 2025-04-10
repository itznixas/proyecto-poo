from fastapi import HTTPException, UploadFile
from sqlmodel import Session, select
from datetime import datetime

from app.models.products_models import Products
from app.models.categories_models import Categories
from app.service.upload_imagen_service import upload_file_cloud
from app.schemas.products_schemas import ProductsCreatedSchemas, ProductsGetAllSchemas
from app.schemas.categories_schemas import CategoriesSearchSchemas

async def products_create_service(data: ProductsCreatedSchemas, file: UploadFile, session: Session):
    if not file:
        raise HTTPException(status_code=400, detail="El archivo de imagen es requerido")

    try:
        image_url = await upload_file_cloud(file)  # Subimos la imagen
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al subir la imagen: {str(e)}")

    categaries = search_category(data.id_categories, session) 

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

    return new_product


def products_get_all_service ( session: Session):
    statement = select(Products)
    product = session.exec(statement).all()
    return product


def search_category(category_id: int, session: Session):
    category = session.exec(select(Categories).where(Categories.id == category_id)).first()

    if not category:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")

    return category
from fastapi import HTTPException, UploadFile
from sqlmodel import Session
from datetime import datetime

from app.models.categories_models import Categories
from app.service.upload_imagen_service import upload_file_cloud


async def categories_create_service(name_categories: str, file: UploadFile, session: Session):
    if not file:
        raise HTTPException(status_code=400, detail="El archivo de imagen es requerido")

    try:
        image_url = await upload_file_cloud(file)  # Subimos la imagen
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al subir la imagen: {str(e)}")
  
    new_categories = Categories(  
        name=name_categories,
        url=image_url,  
        created_at=datetime.utcnow()
    )

    session.add(new_categories)
    session.commit()
    session.refresh(new_categories)

    return new_categories

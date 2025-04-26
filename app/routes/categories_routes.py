from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form, status

from app.schemas.categories_schemas import CategoriesCreatedSchemas, CategoriesResponseSchemas, CategoriesGetAllSchemas
from app.service.categories_service import categories_create_service, categories_get_all_service
from app.database.database_connect import get_session
from app.utils.docs.categories_docs import get_all_categories_docs, create_category_docs
from app.utils.logs.logger_config import logger 
from sqlmodel import select, Session
from typing import List

router = APIRouter(prefix=("/category"),  tags=["Category"])  
 
@router.post("/create", status_code=status.HTTP_200_OK, **create_category_docs())
def create_categories(
    data: CategoriesCreatedSchemas,  
    session: Session = Depends(get_session)
):  
    try:
        category =  categories_create_service(data, session)
        logger.info(f"✅ Categoria creado exitosamente: {category}")
        return {"message": "Recibido correctamente"}
    except Exception as e:
        logger.exception("💥 Error al crear producto")
        raise HTTPException(status_code=500, detail="Error interno al crear el Categoria")


   


@router.get("/categories",
    response_model=List[CategoriesGetAllSchemas], status_code=status.HTTP_200_OK, **get_all_categories_docs())
def get_all_categories( session: Session = Depends(get_session)):
    try:
        category = categories_get_all_service( session)
        return category
    except Exception as e:
        logger.exception("💥 Error al crear Categoria")
        raise HTTPException(status_code=500, detail="Error interno al crear el Categoria")

 
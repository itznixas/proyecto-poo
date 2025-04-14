from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form, status

from app.schemas.categories_schemas import CategoriesCreatedSchemas, CategoriesResponseSchemas, CategoriesGetAllSchemas
from app.service.categories_service import categories_create_service, categories_get_all_service
from app.database.database_connect import get_session

from sqlmodel import select, Session
from typing import List

router = APIRouter(prefix=("/category"),  tags=["Category"]) 
 
@router.post("/create", status_code=status.HTTP_200_OK)
def create_categories(
    data: CategoriesCreatedSchemas, 
    session: Session = Depends(get_session)
):  
    category =  categories_create_service(data, session)
    return {"message": "Recibido correctamente"}


@router.get("/categories", response_model=List[CategoriesGetAllSchemas], status_code=status.HTTP_200_OK)
def get_all_categories(
    session: Session = Depends(get_session)
):
    category = categories_get_all_service( session)
    return category
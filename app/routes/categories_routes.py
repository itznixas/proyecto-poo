from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form

from app.schemas.categories_schemas import CategoriesCreatedSchemas, CategoriesResponseSchemas
from app.service.categories_service import categories_create_service
from app.database.database_connect import get_session

from sqlmodel import select, Session

router = APIRouter(prefix=("/categories")) 
 
@router.post("/create")
def create_categories(
    name_categories: CategoriesCreatedSchemas, 
    session: Session = Depends(get_session)
):
    
    category =  categories_create_service(name_categories, session)

    return {"message": "Recibido correctamente"}
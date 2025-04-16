from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlmodel import Session
from typing import List
from app.database.database_connect import get_session
from app.service.products_service import products_create_service, product_get_by_id_service
from app.schemas.products_schemas import ProductsCreatedSchemas, ProductsGetAllSchemas
from app.service.products_service import products_get_all_service

router = APIRouter(prefix="/product", tags=["Products"])  


@router.post("/create")
async def create_products(
    name: str = Form(...),
    description: str = Form(...),
    price: float = Form(...),
    id_categories: int = Form(...), 
    file: UploadFile = File(...),
    session: Session = Depends(get_session)
):
  
    product_data = ProductsCreatedSchemas(
        name=name,
        description=description,
        price=price,
        id_categories=id_categories
    )

    # Llamar al servicio para crear el producto
    new_product = await products_create_service(product_data, file, session)

    return {"message": "Producto creado correctamente", "product": new_product}

@router.get("/products", response_model=List[ProductsGetAllSchemas])
def product_get_all(session: Session = Depends(get_session)):
    return products_get_all_service(session) 

@router.get("/products/{product_id}", response_model=ProductsGetAllSchemas)
def get_product_by_id(product_id: int, session: Session = Depends(get_session)):
     product = product_get_by_id_service(product_id, session)
     if not product:
         raise HTTPException(status_code=404, detail="Producto no encontrado")
     return product
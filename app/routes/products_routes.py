from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlmodel import Session
from app.database.database_connect import get_session
from app.service.products_service import products_create_service
from app.schemas.products_schemas import ProductsCreatedSchemas

router = APIRouter(prefix="/products")  # Sin paréntesis


@router.post("/create")
async def create_products(
    name: str = Form(...),
    description: str = Form(...),
    price: float = Form(...),
    id_categories: int = Form(...), 
    file: UploadFile = File(...),
    session: Session = Depends(get_session)
):
    # Crear el esquema de datos
    product_data = ProductsCreatedSchemas(
        name=name,
        description=description,
        price=price,
        id_categories=id_categories
    )

    # Llamar al servicio para crear el producto
    new_product = await products_create_service(product_data, file, session)

    return {"message": "Producto creado correctamente", "product": new_product}

from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from config import ALLOWED_ORIGINS  # si creaste config.py
from app.database.database_connect import create_db_and_engine
from app.routes.categories_routes import router as create_categories
from app.routes.products_routes import router as create_products
from app.routes.clients_routes import router as create_client
from app.routes.cart_routes import router as ceate_cart
from app.routes.order_routes import router as create_order
from app.routes.order_details_routes import router as create_order_detail
import app.models.products_models
import app.models.categories_models
import app.models.clients_models
import app.models.orders_models
import app.models.orders_details 
import app.models.cart_item_models
import app.models.cart_models

app = FastAPI()
 
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,  # ["*"] si estás testeando
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read():
    print("Hello ")


@app.on_event("startup")
def on_startup():
    print("Creando las tablas en la base de datos..")
    create_db_and_engine()
    print("Tablas creadas ")

app.include_router(create_categories)
app.include_router(create_products)
app.include_router(create_client)
app.include_router(ceate_cart)
app.include_router(create_order)
app.include_router(create_order_detail)
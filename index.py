from fastapi import FastAPI, Depends
from app.database.database_connect import create_db_and_engine
from app.routes.categories_routes import router as create_categories
from app.routes.products_routes import router as create_products

import app.models.products_models
import app.models.categories_models
import app.models.clients_models
import app.models.orders_models
import app.models.orders_details 

app = FastAPI()

@app.get("/")
def read():
    print("Hello german")


@app.on_event("startup")
def on_startup():
    print("Creando las tablas en la base de datos..")
    create_db_and_engine()
    print("Tablas creadas ")

app.include_router(create_categories)
app.include_router(create_products)
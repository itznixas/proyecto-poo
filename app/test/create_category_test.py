import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))  # Agrega el directorio raíz al path


import pytest
from fastapi.testclient import TestClient
from index import app  # Importa app desde index.py


client = TestClient(app)  # Crea un cliente de pruebas usando la instancia de FastAPI

def test_create_category():
    # Simula una solicitud POST para crear una categoría
    response = client.post(
        "/categories/create", json={"name": "Nueva Categoria"}
    )
    # Verifica que la respuesta sea 200 OK
    assert response.status_code == 200
    # Verifica que el contenido de la respuesta sea correcto
    assert response.json() == {"name": "Nueva Categoria"}

def test_get_categories():
    # Simula una solicitud GET para obtener todas las categorías
    response = client.get("/category/categories")
    assert response.status_code == 200
    # Asegúrate de que la respuesta no esté vacía
    assert len(response.json()) > 0

# Puedes agregar más tests según las rutas que tengas
# docs/categories_docs.py

def create_category_docs():
    return {
        "summary": "Crear nueva categoría",
        "description": """Este endpoint permite crear una nueva categoría en el sistema.

Campos requeridos:
- `name`: Nombre único de la categoría.
""",
        "responses": {
            200: {
                "description": "Categoría creada correctamente",
                "content": {
                    "application/json": {
                        "example": {"message": "Recibido correctamente"}
                    }
                }
            },
            400: {
                "description": "Error de validación o conflicto",
                "content": {
                    "application/json": {
                        "example": {"detail": "Ya existe una categoría con ese nombre"}
                    }
                }
            }
        }
    }

def get_all_categories_docs():
    return {
        "summary": "Obtener todas las categorías",
        "description": "Devuelve una lista de todas las categorías registradas en el sistema.",
        "responses": {
            200: {
                "description": "Lista de categorías",
                "content": {
                    "application/json": {
                        "example": [
                            {"id": 1, "name": "Ropa"},
                            {"id": 2, "name": "Electrónica"},
                            {"id": 3, "name": "Comida"}
                        ]
                    }
                }
            }
        }
    }

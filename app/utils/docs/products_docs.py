# docs/products_docs.py

def generate_product_doc(
    summary: str,
    description: str,
    example_overrides: dict = None,
    required_fields: list = None
):
    base_examples = {
        "name": {"type": "string", "example": "Pizza napolitana"},
        "description": {"type": "string", "example": "Deliciosa pizza con tomate y albahaca"},
        "price": {"type": "number", "example": 19.99},
        "id_categories": {"type": "integer", "example": 2},
        "file": {
            "type": "string",
            "format": "binary",
            "description": "Imagen del producto"
        }
    }

    if example_overrides:
        base_examples.update(example_overrides)

    return {
        "summary": summary,
        "description": description,
        "openapi_extra": {
            "requestBody": {
                "content": {
                    "multipart/form-data": {
                        "schema": {
                            "type": "object",
                            "properties": base_examples,
                            "required": required_fields or list(base_examples.keys())
                        }
                    }
                }
            }
        }
    }

# docs/products_docs.py

def create_product_docs():
    return {
        "summary": "Crear nuevo producto",
        "description": """Endpoint para crear nuevos productos en el sistema.

Requiere:
- Todos los campos del formulario son obligatorios
- La imagen debe ser en formato JPG, PNG o WEBP
- Tamaño máximo de imagen: 5MB
""",
        "responses": {
            200: {
                "description": "Producto creado exitosamente",
                "content": {
                    "application/json": {
                        "examples": {
                            "success": {
                                "summary": "Producto creado",
                                "value": {
                                    "message": "Producto creado",
                                    "product_id": 123,
                                    "image_url": "uploads/products/123.jpg"
                                }
                            }
                        }
                    }
                }
            },
            422: {
                "description": "Datos inválidos",
                "content": {
                    "application/json": {
                        "example": {"detail": "El precio debe ser mayor que 0"}
                    }
                }
            }
        }
    }

# docs/products_docs.py

def get_product_by_id_docs():
    return {
        "summary": "Obtener producto por ID",
        "description": "Este endpoint permite consultar un producto específico por su ID.",
        "responses": {
            200: {
                "description": "Producto encontrado",
                "content": {
                    "application/json": {
                        "example": {
                            "id": 1,
                            "name": "Pizza napolitana",
                            "description": "Pizza con tomate, mozzarella y albahaca",
                            "price": 19.99,
                            "url": "uploads/products/1.jpg",
                            "category_id": 2,
                            "active": True,
                            "created_at": "2025-04-24T18:05:00"
                        }
                    }
                }
            },
            404: {
                "description": "Producto no encontrado",
                "content": {
                    "application/json": {
                        "example": {"detail": "Producto no encontrado"}
                    }
                }
            }
        }
    }

# docs/products_docs.py

def get_all_products_docs():
    return {
        "summary": "Listar todos los productos",
        "description": "Obtiene todos los productos registrados en el sistema.",
        "responses": {
            200: {
                "description": "Lista de productos obtenida correctamente",
                "content": {
                    "application/json": {
                        "example": [
                            {
                                "id": 1,
                                "name": "Pizza napolitana",
                                "description": "Pizza con tomate, mozzarella y albahaca",
                                "price": 19.99,
                                "url": "uploads/products/1.jpg",
                                "category_id": 2,
                                "active": True,
                                "created_at": "2025-04-24T18:05:00"
                            }
                        ]
                    }
                }
            }
        }
    }

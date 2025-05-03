from fastapi import status

def create_cart_docs():
    return {
        "summary": "Crear un nuevo carrito",
        "description": """
## Crea un nuevo carrito de compras asociado a una sesión

- El frontend debe proporcionar un UUID único como session_id
- El carrito se inicia vacío (quantity = 0)
""",
        "responses": {
            status.HTTP_201_CREATED: {
                "description": "Carrito creado exitosamente",
                "content": {
                    "application/json": {
                        "example": {
                            "message": "Cart created successfully",
                            "cart_id": 5
                        }
                    }
                }
            },
            status.HTTP_400_BAD_REQUEST: {
                "description": "Error de validación",
                "content": {
                    "application/json": {
                        "example": {
                            "detail": "Cart already exists for this session."
                        }
                    }
                }
            }
        }
    }

def add_to_cart_docs():
    return {
        "summary": "Agregar items al carrito",
        "description": """
## Agrega uno o múltiples productos al carrito

- Actualiza cantidades si el producto ya existe
- Calcula automáticamente subtotales
""",
        "responses": {
            status.HTTP_200_OK: {
                "description": "Items agregados correctamente",
                "content": {
                    "application/json": {
                        "example": {
                            "message": "Items added successfully to cart",
                            "cart_id": 5,
                            "total_amount": 150.00
                        }
                    }
                }
            },
            status.HTTP_404_NOT_FOUND: {
                "description": "Carrito no encontrado",
                "content": {
                    "application/json": {
                        "example": {
                            "detail": "Cart with ID 5 not found"
                        }
                    }
                }
            }
        }
    }

def get_all_carts_docs():
    return {
        "summary": "Obtener todos los carritos",
        "description": """
## Retorna una lista con todos los carritos en la base de datos

- Incluye cantidades totales
""",
        "responses": {
            status.HTTP_200_OK: {
                "description": "Lista de carritos obtenida exitosamente"
            },
            status.HTTP_500_INTERNAL_SERVER_ERROR: {
                "description": "Error al obtener los carritos"
            }
        }
    }

def get_cart_by_id_docs():
    return {
        "summary": "Obtener carrito por ID",
        "description": """
## Devuelve los datos de un carrito y sus productos

- Incluye cantidades, precios y subtotales
""",
        "responses": {
            status.HTTP_200_OK: {
                "description": "Carrito encontrado correctamente",
                "content": {
                    "application/json": {
                        "example": {
                            "id": "abc123",
                            "session_id": "abc123",
                            "quantity": 3,
                            "cart_items": [
                                {
                                    "product_id": 1,
                                    "quantity": 2,
                                    "unit_price": 20.00,
                                    "subtotal": 40.00
                                }
                            ]
                        }
                    }
                }
            },
            status.HTTP_404_NOT_FOUND: {
                "description": "Carrito no encontrado",
                "content": {
                    "application/json": {
                        "example": {
                            "detail": "Cart not found"
                        }
                    }
                }
            }
        }
    }

def delete_cart_docs():
    return {
        "summary": "Eliminar un carrito",
        "description": """
## Elimina un carrito y todos sus productos asociados

- Se usa el `session_id` como identificador
""",
        "responses": {
            status.HTTP_200_OK: {
                "description": "Carrito eliminado correctamente",
                "content": {
                    "application/json": {
                        "example": "Eliminado"
                    }
                }
            },
            status.HTTP_404_NOT_FOUND: {
                "description": "Carrito no encontrado",
                "content": {
                    "application/json": {
                        "example": {
                            "detail": "Cart with id abc123 not found"
                        }
                    }
                }
            },
            status.HTTP_500_INTERNAL_SERVER_ERROR: {
                "description": "Error al eliminar el carrito"
            }
        }
    }

def update_cart_docs():
    return {
        "summary": "Actualizar carrito completo",
        "description": """
## Reemplaza todos los productos de un carrito con nuevos datos

- Elimina los productos anteriores
- Recalcula subtotales y cantidades
""",
        "responses": {
            status.HTTP_200_OK: {
                "description": "Carrito actualizado correctamente",
                "content": {
                    "application/json": {
                        "example": {
                            "message": "Cart updated successfully",
                            "cart_id": "abc123",
                            "session_id": "abc123",
                            "total_items": 4,
                            "total_amount": 120.00
                        }
                    }
                }
            },
            status.HTTP_404_NOT_FOUND: {
                "description": "Producto o carrito no encontrado",
                "content": {
                    "application/json": {
                        "example": {
                            "detail": "Product with ID 10 not found"
                        }
                    }
                }
            },
            status.HTTP_500_INTERNAL_SERVER_ERROR: {
                "description": "Error al actualizar el carrito"
            }
        }
    }

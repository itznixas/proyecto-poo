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
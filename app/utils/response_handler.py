from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from typing import Any

class ResponseHandler:
    @staticmethod
    def success(data: Any = None, message: str = "Operación exitosa", status_code: int = 200):
        return JSONResponse(
            status_code=status_code,
            content=jsonable_encoder({
                "status": "success",
                "message": message,
                "data": data
            })
        )

    @staticmethod
    def error(message: str = "Ocurrió un error", status_code: int = 400, details: Any = None):
        return JSONResponse(
            status_code=status_code,
            content=jsonable_encoder({
                "status": "error",
                "message": message,
                "details": details
            })
        )

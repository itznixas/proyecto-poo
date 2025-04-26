from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
from app.utils.response_handler import ResponseHandler
from app.core.logger import logger

async def http_exception_handler(request: Request, exc: StarletteHTTPException):
    logger.warning(f"HTTP error: {exc.detail} - Path: {request.url.path}")
    return ResponseHandler.error(message=exc.detail, status_code=exc.status_code)

async def validation_exception_handler(request: Request, exc: RequestValidationError):
    logger.warning(f"Validation error: {exc.errors()} - Path: {request.url.path}")
    return ResponseHandler.error(message="Datos inválidos", status_code=422, details=exc.errors())

async def generic_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled error: {exc} - Path: {request.url.path}")
    return ResponseHandler.error(message="Error interno", status_code=500, details=str(exc))

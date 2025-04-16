from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form, status
from sqlmodel import Session
from typing import List
from app.database.database_connect import get_session

from app.service.clients_service import clients_create_service
from app.schemas.clients_schemas import ClientCreateSchema


router = APIRouter(prefix="/client", tags=["Clients"])  

@router.post("/create", status_code=status.HTTP_200_OK)
def create_client(data: ClientCreateSchema,
session: Session = Depends(get_session)):

    client = clients_create_service(data, session)
    return {"message": "Recibido correctamente"}
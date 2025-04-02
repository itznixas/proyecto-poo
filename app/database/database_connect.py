
from sqlmodel import SQLModel, create_engine, Session
from typing import Annotated
from fastapi import Depends
import os
from dotenv import load_dotenv

load_dotenv()  # 👈 Esto debe ir ANTES de cualquier os.getenv()

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST", "db")
DB_PORT = os.getenv("DB_PORT", "3306")
DB_NAME = os.getenv("DB_NAME")

DATABASE_URL = f"mysql+mysqlconnector://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

connect_args = {
    "use_pure": True,
    "charset": "utf8mb4",
}

engine = create_engine(
    DATABASE_URL,
    echo=True,  # Solo para desarrollo
    pool_pre_ping=True,
    pool_size=5,
    pool_recycle=3600,  # ✅ aquí es válido
    connect_args=connect_args,
)


def create_db_and_engine():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session

SessionDep = Annotated[Session, Depends(get_session)]

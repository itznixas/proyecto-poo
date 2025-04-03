import cloudinary
import cloudinary.uploader
import os
from dotenv import load_dotenv
from fastapi import File, UploadFile, HTTPException, status
from fastapi.responses import JSONResponse

load_dotenv()

cloudinary.config(
    cloud_name=os.getenv("CLOUD_NAME"),
    api_key=os.getenv("API_KEY_CLOUDINARY"),
    api_secret=os.getenv("API_SECRET_CLOUDINARY"),
    secure=True
)


ALLOWED_MIME_TYPES = {"image/jpeg", "image/png", "image/webp", "image/jpg"}


async def upload_file_cloud(file: UploadFile = File(...)) -> str:

    if file.content_type not in ALLOWED_MIME_TYPES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Tipo de archivo no permitido. Solo se aceptan .jpg, .jpeg, .png, .webp"
        )

    try:
        # Subir archivo a Cloudinary
        result = cloudinary.uploader.upload(
            file.file, 
            resource_type="image",
            folder="fastapi_uploads"
        )
        return result["secure_url"]

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al subir la imagen: {str(e)}"
        )

import logging
import os

# Crear carpeta de logs si no existe
if not os.path.exists("logs"):
    os.makedirs("logs")

# Crear logger principal
logger = logging.getLogger("fastapi_logger")
logger.setLevel(logging.DEBUG)

# Formato de log
formato = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')

# Handler para archivo
file_handler = logging.FileHandler("logs/app.log", encoding='utf-8')
file_handler.setFormatter(formato)

# Handler para consola
console_handler = logging.StreamHandler()
console_handler.setFormatter(formato)

# Agregar handlers solo si no están ya
if not logger.hasHandlers():
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

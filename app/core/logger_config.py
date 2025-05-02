import logging
import os
import sys

# Crear carpeta de logs si no existe
if not os.path.exists("logs"):
    os.makedirs("logs")

# Formato de log
LOG_FORMAT = "%(asctime)s - %(levelname)s - %(message)s"
DATE_FORMAT = "%Y-%m-%d %H:%M:%S"

# Colores ANSI para consola (opcional)
COLORS = {
    'DEBUG': '\033[94m',     # Azul
    'INFO': '\033[92m',      # Verde
    'WARNING': '\033[93m',   # Amarillo
    'ERROR': '\033[91m',     # Rojo
    'CRITICAL': '\033[1;91m' # Rojo intenso
}
RESET_COLOR = '\033[0m'

class ColorFormatter(logging.Formatter):
    def format(self, record):
        log_fmt = f"{COLORS.get(record.levelname, '')}{LOG_FORMAT}{RESET_COLOR}"
        formatter = logging.Formatter(log_fmt, DATE_FORMAT)
        return formatter.format(record)

# Crear logger principal
logger = logging.getLogger("fastapi_logger")
logger.setLevel(logging.DEBUG)

# Handler para archivo
file_handler = logging.FileHandler("logs/app.log", encoding='utf-8')
file_handler.setFormatter(logging.Formatter(LOG_FORMAT, DATE_FORMAT))

# Handler para consola (con colores)
console_handler = logging.StreamHandler(sys.stdout)
console_handler.setFormatter(ColorFormatter())

# Agregar handlers solo si no están ya
if not logger.hasHandlers():
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

# Ejemplo de uso
logger.debug("Este es un mensaje de DEBUG")
logger.info("Este es un mensaje de INFO")
logger.warning("Este es un mensaje de WARNING")
logger.error("Este es un mensaje de ERROR")
logger.critical("Este es un mensaje de CRITICAL")

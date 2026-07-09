from loguru import logger
import os

# Crée automatiquement le dossier logs
os.makedirs("logs", exist_ok=True)

logger.add(
    "logs/botpronoia.log",
    rotation="10 MB",
    retention="30 days",
    level="INFO",
    encoding="utf-8"
)
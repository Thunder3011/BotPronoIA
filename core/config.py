import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    APP_NAME = "BotPronoIA"
    ENV = os.getenv("ENV", "development")

    DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")

    DB_USER = os.getenv("DB_USER")
    DB_PASSWORD = os.getenv("DB_PASSWORD")
    DB_HOST = os.getenv("DB_HOST", "localhost")
    DB_PORT = os.getenv("DB_PORT", "5432")
    DB_NAME = os.getenv("DB_NAME")

    SPORTMONKS_TOKEN = os.getenv("SPORTMONKS_TOKEN")
    API_FOOTBALL_KEY = os.getenv("API_FOOTBALL_KEY")

    DATABASE_URL = os.getenv(
    "DATABASE_URL",
    (
        f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}"
        f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    ),

    )


settings = Settings()
import os
from dotenv import load_dotenv

load_dotenv()

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
SPORTMONKS_TOKEN = os.getenv("SPORTMONKS_TOKEN")

if not DISCORD_TOKEN:
    raise ValueError("DISCORD_TOKEN manquant dans .env")

if not SPORTMONKS_TOKEN:
    raise ValueError("SPORTMONKS_TOKEN manquant dans .env")
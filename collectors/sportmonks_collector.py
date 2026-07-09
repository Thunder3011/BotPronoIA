import os
import requests
from dotenv import load_dotenv

load_dotenv()

SPORTMONKS_TOKEN = os.getenv("SPORTMONKS_TOKEN")
BASE_URL = "https://api.sportmonks.com/v3/football"


def sportmonks_get(endpoint, params=None):
    if params is None:
        params = {}

    if not SPORTMONKS_TOKEN:
        print("⚠️ SPORTMONKS_TOKEN manquant dans .env")
        return {"data": []}

    params["api_token"] = SPORTMONKS_TOKEN
    url = f"{BASE_URL}/{endpoint}"

    try:
        response = requests.get(url, params=params, timeout=20)
    except requests.RequestException as error:
        print("⚠️ SportMonks indisponible (réseau ou abonnement limité).")
        return {"data": []}

    try:
        data = response.json()
    except ValueError:
        print("⚠️ Réponse SportMonks invalide")
        return {"data": []}

    if response.status_code != 200:
        print("❌ SportMonks erreur :", response.status_code)
        print(data)
        return {"data": []}

    return data


def search_leagues(query):
    return sportmonks_get(f"leagues/search/{query}")


def get_fixtures_by_date(date):
    return sportmonks_get(f"fixtures/date/{date}")


if __name__ == "__main__":
    data = get_fixtures_by_date("2026-07-09")
    print(data)

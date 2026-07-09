import os
import requests
from dotenv import load_dotenv

load_dotenv()

SPORTMONKS_TOKEN = os.getenv("SPORTMONKS_TOKEN")
BASE_URL = "https://api.sportmonks.com/v3/football"


def sportmonks_get(endpoint, params=None):
    """Appel générique SportMonks. Retourne toujours un dict."""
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
        print("❌ Erreur réseau SportMonks :", error)
        return {"data": []}

    try:
        data = response.json()
    except ValueError:
        print("❌ Réponse SportMonks non JSON :", response.text[:300])
        return {"data": []}

    if response.status_code != 200:
        print("❌ SportMonks erreur :", response.status_code)
        print(data)
        return {"data": []}

    return data


def get_leagues(search=None):
    """Compatibilité ancienne architecture : renvoie une liste de ligues."""
    endpoint = f"leagues/search/{search}" if search else "leagues"
    data = sportmonks_get(endpoint)
    return data.get("data", [])


def get_matches_by_league(league_id: int):
    """Compatibilité ancienne architecture : fixtures par ligue si disponible dans l'abonnement."""
    data = sportmonks_get(f"fixtures/leagues/{league_id}")
    return data.get("data", [])


def search_sportmonks_matches():
    """Point d'entrée futur pour le collecteur multi-sources."""
    return []


if __name__ == "__main__":
    print(get_leagues("World Cup"))

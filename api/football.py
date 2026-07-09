import requests
from settings import API_FOOTBALL_KEY

BASE_URL = "https://v3.football.api-sports.io"

headers = {
    "x-apisports-key": API_FOOTBALL_KEY
}


def get_world_cup_matches():
    url = f"{BASE_URL}/fixtures"

    params = {
        "league": 1,
        "season": 2026
    }

    response = requests.get(url, headers=headers, params=params)

    print("STATUS CODE :", response.status_code)
    print("RÉPONSE API :", response.text)

    if response.status_code != 200:
        return []

    data = response.json()
    return data.get("response", [])
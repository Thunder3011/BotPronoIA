import os
import requests
from dotenv import load_dotenv

from database.database import execute_query

load_dotenv()

API_KEY = os.getenv("API_FOOTBALL_KEY")
BASE_URL = "https://v3.football.api-sports.io"

LEAGUE_ID = 1
SEASON = 2026


def get_headers():
    return {"x-apisports-key": API_KEY}


def get_world_cup_matches():
    url = f"{BASE_URL}/fixtures"

    params = {
        "league": LEAGUE_ID,
        "season": SEASON
    }

    response = requests.get(url, headers=get_headers(), params=params)

    if response.status_code != 200:
        print("❌ Erreur API :", response.status_code)
        print(response.text)
        return []

    data = response.json()
    return data.get("response", [])


def save_matches_to_database(matches):
    for match in matches:
        fixture = match["fixture"]
        teams = match["teams"]
        goals = match["goals"]
        league = match["league"]

        external_id = str(fixture["id"])
        league_id = league["id"]
        season_id = league["season"]

        home_team = teams["home"]["name"]
        away_team = teams["away"]["name"]

        match_date = fixture["date"]
        status = fixture["status"]["short"]

        home_score = goals["home"]
        away_score = goals["away"]

        execute_query("""
            INSERT INTO matches (
                external_id,
                league_id,
                season_id,
                home_team,
                away_team,
                match_date,
                home_score,
                away_score,
                status
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(external_id)
            DO UPDATE SET
                home_team = excluded.home_team,
                away_team = excluded.away_team,
                match_date = excluded.match_date,
                home_score = excluded.home_score,
                away_score = excluded.away_score,
                status = excluded.status
        """, (
            external_id,
            league_id,
            season_id,
            home_team,
            away_team,
            match_date,
            home_score,
            away_score,
            status
        ))

    print(f"✅ {len(matches)} matchs enregistrés en base.")


if __name__ == "__main__":
    matches = get_world_cup_matches()
    print(f"Nombre de matchs récupérés : {len(matches)}")

    save_matches_to_database(matches)
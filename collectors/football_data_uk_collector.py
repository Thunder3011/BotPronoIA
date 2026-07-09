import csv
import requests
from io import StringIO
from datetime import datetime

from schemas.match_data import MatchData


BASE_URL = "https://www.football-data.co.uk/mmz4281"


def build_url(season_code: str, league_code: str):
    return f"{BASE_URL}/{season_code}/{league_code}.csv"


def parse_date(date_str: str):
    for fmt in ("%d/%m/%Y", "%d/%m/%y"):
        try:
            return datetime.strptime(date_str, fmt).isoformat()
        except ValueError:
            continue

    raise ValueError(f"Date invalide : {date_str}")


def get_matches_from_football_data_uk(
    season_code="2324",
    league_code="E0",
    competition="Premier League"
):
    url = build_url(season_code, league_code)

    response = requests.get(url, timeout=20)
    response.raise_for_status()

    content = response.text
    reader = csv.DictReader(StringIO(content))

    matches = []

    for row in reader:
        if not row.get("HomeTeam") or not row.get("AwayTeam"):
            continue

        if not row.get("FTHG") or not row.get("FTAG"):
            continue

        match_date = parse_date(row["Date"])

        external_id = (
            f"football-data-uk-{season_code}-{league_code}-"
            f"{row['Date']}-{row['HomeTeam']}-{row['AwayTeam']}"
        ).replace(" ", "-").lower()

        matches.append(
            MatchData(
                source="football_data_uk",
                external_id=external_id,
                sport="football",
                competition=competition,
                season=season_code,
                home_team=row["HomeTeam"],
                away_team=row["AwayTeam"],
                match_date=match_date,
                home_score=int(row["FTHG"]),
                away_score=int(row["FTAG"]),
                status="finished",
            )
        )

    return matches


if __name__ == "__main__":
    matches = get_matches_from_football_data_uk()
    print(f"{len(matches)} matchs chargés depuis football-data.co.uk")
    print(matches[0] if matches else "Aucun match")
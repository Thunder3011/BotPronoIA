from pathlib import Path

from collectors.csv_collector import get_matches_from_csv
from collectors.football_data_uk_collector import get_matches_from_football_data_uk


FOOTBALL_DATA_UK_FILES = {
    "premier_league": ("E0", "Premier League"),
    "ligue_1": ("F1", "Ligue 1"),
    "liga": ("SP1", "Liga"),
    "serie_a": ("I1", "Serie A"),
    "bundesliga": ("D1", "Bundesliga"),
}


def detect_football_data_uk_file(csv_file: Path):
    name = csv_file.stem

    for league_name, data in FOOTBALL_DATA_UK_FILES.items():
        if name.startswith(league_name):
            season = name.split("_")[-1]
            league_code, competition = data
            return season, league_code, competition

    return None


def get_all_csv_matches(folder="data/historical"):
    matches = []
    folder = Path(folder)

    csv_files = list(folder.rglob("*.csv"))

    print(f"📂 {len(csv_files)} fichiers CSV trouvés.")

    for csv_file in csv_files:
        print(f"📄 Lecture : {csv_file.name}")

        try:
            detected = detect_football_data_uk_file(csv_file)

            if detected:
                season, league_code, competition = detected

                matches.extend(
                    get_matches_from_football_data_uk(
                        season_code=season,
                        league_code=league_code,
                        competition=competition
                    )
                )
            else:
                matches.extend(get_matches_from_csv(str(csv_file)))

        except Exception as error:
            print(f"❌ {csv_file.name} : {error}")

    print(f"⚽ {len(matches)} matchs chargés.")
    return matches


if __name__ == "__main__":
    get_all_csv_matches()
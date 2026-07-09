from collectors.football_data_uk_collector import get_matches_from_football_data_uk
from collectors.collector_manager import CollectorManager


LEAGUES = {
    "E0": "Premier League",
    "F1": "Ligue 1",
    "SP1": "Liga",
    "I1": "Serie A",
    "D1": "Bundesliga",
}

SEASONS = [
    "2223",
    "2324",
    "2425",
]


def main():
    all_matches = []

    for season_code in SEASONS:
        for league_code, competition in LEAGUES.items():
            print(f"📥 Import {competition} saison {season_code}")

            try:
                matches = get_matches_from_football_data_uk(
                    season_code=season_code,
                    league_code=league_code,
                    competition=competition
                )

                print(f"✅ {len(matches)} matchs récupérés")
                all_matches.extend(matches)

            except Exception as error:
                print(f"❌ Erreur {competition} {season_code} : {error}")

    print(f"⚽ Total récupéré : {len(all_matches)} matchs")

    manager = CollectorManager()
    manager.save_matches(all_matches)

    print("✅ Import football-data.co.uk terminé.")


if __name__ == "__main__":
    main()
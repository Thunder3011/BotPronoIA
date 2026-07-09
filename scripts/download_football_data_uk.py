from core.download_manager import DownloadManager


BASE_URL = "https://www.football-data.co.uk/mmz4281"

LEAGUES = {
    "E0": "premier_league",
    "F1": "ligue_1",
    "SP1": "liga",
    "I1": "serie_a",
    "D1": "bundesliga",
}

SEASONS = [
    "2223",
    "2324",
    "2425",
]


def main():
    downloader = DownloadManager()

    for season in SEASONS:
        for league_code, league_name in LEAGUES.items():
            url = f"{BASE_URL}/{season}/{league_code}.csv"
            output_path = f"data/raw/football_data_uk/{league_name}_{season}.csv"

            try:
                downloader.download_file(url, output_path)
            except Exception as error:
                print(f"❌ Erreur {league_name} {season} : {error}")


if __name__ == "__main__":
    main()
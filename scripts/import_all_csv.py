from collectors.folder_csv_collector import get_all_csv_matches
from collectors.collector_manager import CollectorManager


def main():
    print("🚀 Import global des CSV football-data.co.uk")

    matches = get_all_csv_matches("data/raw/football_data_uk")

    manager = CollectorManager()
    manager.save_matches(matches)

    print(f"✅ Import terminé : {len(matches)} matchs traités.")


if __name__ == "__main__":
    main()
from collectors.folder_csv_collector import get_all_csv_matches
from collectors.collector_manager import CollectorManager
from services.import_service import ImportService


def main():
    print("🚀 Import global des CSV football-data.co.uk")

    def import_callback():
        matches = get_all_csv_matches("data/raw/football_data_uk")

        manager = CollectorManager()
        manager.save_matches(matches)

        return len(matches)

    ImportService().run_import(
        source="football_data_uk",
        competition="all",
        season="multiple",
        file_path="data/raw/football_data_uk",
        callback=import_callback,
    )

    print("✅ Import global terminé.")


if __name__ == "__main__":
    main()
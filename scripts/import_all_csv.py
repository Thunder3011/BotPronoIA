from collectors.folder_csv_collector import get_all_csv_matches
from collectors.collector_manager import CollectorManager


def main():

    print("🚀 Import global des CSV")

    matches = get_all_csv_matches()

    manager = CollectorManager()
    manager.save_matches(matches)

    print("✅ Import terminé.")


if __name__ == "__main__":
    main()
from collectors.csv_collector import get_matches_from_csv
from collectors.collector_manager import CollectorManager


def import_historical_csv():
    print("📥 Import historique CSV...")

    matches = get_matches_from_csv("data/historical_matches.csv")

    manager = CollectorManager()
    manager.save_matches(matches)

    print(f"✅ Import terminé : {len(matches)} matchs traités.")


if __name__ == "__main__":
    import_historical_csv()
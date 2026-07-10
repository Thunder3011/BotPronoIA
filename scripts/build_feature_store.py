from services.feature_store_service import FeatureStoreService


def main():
    print("🧠 Construction du Feature Store...")

    result = FeatureStoreService().build_all()

    print("\n✅ Feature Store terminé")
    print("------------------------")
    print(f"Matchs examinés : {result['total_matches']}")
    print(f"Features sauvegardées : {result['saved']}")
    print(f"Matchs ignorés : {result['skipped']}")
    print(f"Erreurs : {result['errors']}")


if __name__ == "__main__":
    main()
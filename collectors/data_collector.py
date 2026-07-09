from collectors.sportmonks_collector import get_fixtures_by_date
from collectors.openfootball_collector import get_manual_world_cup_matches
from normalizers.match_normalizer import normalize_openfootball_match
from collectors.csv_collector import get_matches_from_csv


def collect_matches():
    all_matches = []

    print("🔎 Source 1 : SportMonks...")
    sportmonks_data = get_fixtures_by_date("2026-07-09")

    if sportmonks_data and sportmonks_data.get("data"):
        print("✅ Matchs trouvés via SportMonks")
        # Normalizer SportMonks à ajouter ensuite
    else:
        print("⚠️ Aucun match exploitable via SportMonks")

    print("🔎 Source 2 : OpenFootball / manuel...")
    manual_matches = get_manual_world_cup_matches()

    for raw_match in manual_matches:
        normalized_match = normalize_openfootball_match(raw_match)
        all_matches.append(normalized_match)

    print(f"✅ Total matchs normalisés : {len(all_matches)}")

    print("🔎 Source 3 : CSV historique...")
    csv_matches = get_matches_from_csv("data/historical/international/historical_matches.csv")

    for match in csv_matches:
        all_matches.append(match)

    print(f"✅ Total matchs normalisés : {len(all_matches)}")

    return all_matches


if __name__ == "__main__":
    matches = collect_matches()

    for match in matches:
        print(match)
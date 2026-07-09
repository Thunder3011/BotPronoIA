from collectors.sportmonks_collector import get_fixtures_by_date
from collectors.openfootball_collector import get_manual_world_cup_matches


def collect_matches():
    all_matches = []

    print("🔎 Source 1 : SportMonks...")
    sportmonks_data = get_fixtures_by_date("2026-07-09")

    if sportmonks_data and sportmonks_data.get("data"):
        print("✅ Matchs trouvés via SportMonks")
        # On normalisera SportMonks juste après
    else:
        print("⚠️ Aucun match exploitable via SportMonks")

    print("🔎 Source 2 : OpenFootball / manuel...")
    manual_matches = get_manual_world_cup_matches()
    all_matches.extend(manual_matches)

    print(f"✅ Total matchs collectés : {len(all_matches)}")
    return all_matches


if __name__ == "__main__":
    matches = collect_matches()

    for match in matches:
        print(match)
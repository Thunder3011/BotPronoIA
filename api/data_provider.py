from api.sportmonks import search_sportmonks_matches
from api.football_api import get_world_cup_matches


def get_matches():
    print("🔎 Recherche des matchs via SportMonks...")
    matches = search_sportmonks_matches()

    if matches:
        print(f"✅ {len(matches)} matchs trouvés via SportMonks.")
        return matches

    print("⚠️ Aucun match trouvé via SportMonks.")
    print("🔎 Recherche des matchs via API-Football...")

    matches = get_world_cup_matches()

    if matches:
        print(f"✅ {len(matches)} matchs trouvés via API-Football.")
        return matches

    print("❌ Aucun match trouvé via les sources disponibles.")
    return []


if __name__ == "__main__":
    matches = get_matches()
    print(matches[:3])
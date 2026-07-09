from database.migrations import init_database
from collectors.data_collector import collect_matches
from services.match_service import save_matches
from discord_bot.commands import lancer_bot


def sync_data():
    print("🔄 Synchronisation des données...")
    matches = collect_matches()
    save_matches(matches)
    print("✅ Synchronisation terminée.")


def main():
    init_database()
    sync_data()
    lancer_bot()


if __name__ == "__main__":
    main()
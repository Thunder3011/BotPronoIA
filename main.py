from database.migrations import init_database
from collectors.collector_manager import CollectorManager
from discord_bot.commands import lancer_bot


def sync_data():
    print("🔄 Synchronisation des données...")
    manager = CollectorManager()
    manager.run()
    print("✅ Synchronisation terminée.")

def main():
    init_database()
    sync_data()
    lancer_bot()


if __name__ == "__main__":
    main()
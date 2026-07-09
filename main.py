import argparse

from collectors.collector_manager import CollectorManager
from core.cache import cache
from discord_bot.commands import lancer_bot


def update_data():
    print("🔄 Mise à jour des données...")

    manager = CollectorManager()
    manager.run()

    cache.clear()

    print("✅ Mise à jour terminée.")


def main():
    parser = argparse.ArgumentParser(description="BotPronoIA")

    parser.add_argument(
        "--update",
        action="store_true",
        help="Mettre à jour les données sans lancer le bot Discord"
    )

    parser.add_argument(
        "--bot",
        action="store_true",
        help="Lancer uniquement le bot Discord"
    )

    args = parser.parse_args()

    if args.update:
        update_data()
        return

    if args.bot:
        lancer_bot()
        return

    update_data()
    lancer_bot()


if __name__ == "__main__":
    main()
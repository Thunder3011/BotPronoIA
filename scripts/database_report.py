from engine.analytics_engine import AnalyticsEngine


def main():

    analytics = AnalyticsEngine()

    summary = analytics.database_summary()

    print("\n========== BOTPRONOIA REPORT ==========\n")

    print(f"⚽ Matchs : {summary['matches']}")
    print(f"🏆 Compétitions : {summary['competitions']}")
    print(f"📅 Saisons : {summary['seasons']}")

    print("\nTop compétitions\n")

    competitions = analytics.matches_per_competition()

    for name, total in list(competitions.items())[:15]:
        print(f"{name:<30} {total}")

    print("\nTop saisons\n")

    seasons = analytics.matches_per_season()

    for name, total in seasons.items():
        print(f"{name:<15} {total}")

    analytics.close()


if __name__ == "__main__":
    main()
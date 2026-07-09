from core.database import get_session
from models.match import Match
from models.team import Team


def main():
    session = get_session()

    try:
        matches_count = session.query(Match).count()
        teams_count = session.query(Team).count()

        finished_matches = (
            session.query(Match)
            .filter(Match.home_score.isnot(None))
            .filter(Match.away_score.isnot(None))
            .count()
        )

        print("📊 État de la base BotPronoIA")
        print("---------------------------")
        print(f"Équipes : {teams_count}")
        print(f"Matchs : {matches_count}")
        print(f"Matchs terminés : {finished_matches}")

    finally:
        session.close()


if __name__ == "__main__":
    main()
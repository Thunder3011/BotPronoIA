from core.database import get_session
from repositories.match_repository import MatchRepository
from validators.match_validator import MatchValidator
from services.elo_service import EloService


def save_match(match_data):
    session = get_session()

    try:
        MatchValidator.validate(match_data)

        repo = MatchRepository(session)
        match = repo.save(match_data)

        session.commit()
        session.refresh(match)

        if match.home_score is not None and match.away_score is not None:
            EloService().update_after_match(match)

    except Exception:
        session.rollback()
        raise

    finally:
        session.close()


def save_matches(matches):
    for match in matches:
        save_match(match)

    print(f"✅ {len(matches)} matchs enregistrés avec mise à jour Elo.")
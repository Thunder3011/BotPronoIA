from core.database import get_session
from repositories.match_repository import MatchRepository
from validators.match_validator import MatchValidator


def save_match(match_data):
    session = get_session()

    try:
        MatchValidator.validate(match_data)

        repo = MatchRepository(session)
        repo.save(match_data)

        session.commit()

    except Exception:
        session.rollback()
        raise

    finally:
        session.close()


def save_matches(matches):
    for match in matches:
        save_match(match)

    print(f"✅ {len(matches)} matchs enregistrés via Repository Layer.")
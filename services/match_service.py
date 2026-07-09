from datetime import datetime
from core.database import get_session
from models.match import Match
from services.team_service import get_or_create_team


def save_match(match_data):
    session = get_session()

    try:
        home_team = get_or_create_team(session, match_data.home_team)
        away_team = get_or_create_team(session, match_data.away_team)

        existing_match = (
            session.query(Match)
            .filter(Match.external_id == match_data.external_id)
            .first()
        )

        match_date = datetime.fromisoformat(match_data.match_date)

        if existing_match:
            existing_match.home_team_id = home_team.id
            existing_match.away_team_id = away_team.id
            existing_match.home_team_name = home_team.name
            existing_match.away_team_name = away_team.name
            existing_match.match_date = match_date
            existing_match.home_score = match_data.home_score
            existing_match.away_score = match_data.away_score
            existing_match.status = match_data.status
            existing_match.stadium = match_data.stadium
            existing_match.referee = match_data.referee
        else:
            new_match = Match(
                external_id=match_data.external_id,
                source=match_data.source,
                sport=match_data.sport,
                home_team_id=home_team.id,
                away_team_id=away_team.id,
                home_team_name=home_team.name,
                away_team_name=away_team.name,
                match_date=match_date,
                home_score=match_data.home_score,
                away_score=match_data.away_score,
                status=match_data.status,
                stadium=match_data.stadium,
                referee=match_data.referee,
            )

            session.add(new_match)

        session.commit()

    finally:
        session.close()


def save_matches(matches):
    for match in matches:
        save_match(match)

    print(f"✅ {len(matches)} matchs enregistrés via MatchService.")
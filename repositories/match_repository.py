from datetime import datetime

from models.match import Match
from repositories.base_repository import BaseRepository
from repositories.team_repository import TeamRepository
from schemas.team_data import TeamData
from schemas.match_data import MatchData


class MatchRepository(BaseRepository):

    def get_by_external_id(self, external_id: str):
        return (
            self.session.query(Match)
            .filter(Match.external_id == external_id)
            .first()
        )

    def save(self, data: MatchData):

        team_repo = TeamRepository(self.session)

        home_team = team_repo.save(
            TeamData(
                source=data.source,
                external_id=None,
                name=data.home_team,
                country=None,
                fifa_code=None,
                logo_url=None
            )
        )

        away_team = team_repo.save(
            TeamData(
                source=data.source,
                external_id=None,
                name=data.away_team,
                country=None,
                fifa_code=None,
                logo_url=None
            )
        )

        match_date = datetime.fromisoformat(data.match_date)

        match = self.get_by_external_id(data.external_id)

        if match:
            match.home_team_id = home_team.id
            match.away_team_id = away_team.id
            match.home_team_name = home_team.name
            match.away_team_name = away_team.name
            match.match_date = match_date
            match.status = data.status
            match.home_score = data.home_score
            match.away_score = data.away_score
            match.source = data.source
            return match

        match = Match(
            external_id=data.external_id,
            source=data.source,
            sport=data.sport,
            home_team_id=home_team.id,
            away_team_id=away_team.id,
            home_team_name=home_team.name,
            away_team_name=away_team.name,
            match_date=match_date,
            status=data.status,
            home_score=data.home_score,
            away_score=data.away_score,
        )

        self.add(match)

        return match
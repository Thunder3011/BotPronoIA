from datetime import datetime

from models.match import Match
from repositories.base_repository import BaseRepository
from repositories.competition_repository import CompetitionRepository
from repositories.season_repository import SeasonRepository
from repositories.team_repository import TeamRepository
from schemas.match_data import MatchData
from schemas.team_data import TeamData


class MatchRepository(BaseRepository):

    def get_by_external_id(self, external_id: str):
        return (
            self.session.query(Match)
            .filter(Match.external_id == external_id)
            .first()
        )

    def save(self, data: MatchData):
        team_repository = TeamRepository(self.session)
        competition_repository = CompetitionRepository(self.session)
        season_repository = SeasonRepository(self.session)

        home_team = team_repository.save(
            TeamData(
                source=data.source,
                external_id=None,
                name=data.home_team,
                country=None,
                fifa_code=None,
                logo_url=None,
            )
        )

        away_team = team_repository.save(
            TeamData(
                source=data.source,
                external_id=None,
                name=data.away_team,
                country=None,
                fifa_code=None,
                logo_url=None,
            )
        )

        competition = competition_repository.get_or_create(
            name=data.competition,
            sport=data.sport,
        )

        season = season_repository.get_or_create(
            name=data.season,
            competition_id=competition.id if competition else None,
        )

        match_date = self.parse_match_date(data.match_date)

        match = self.get_by_external_id(data.external_id)

        if match:
            match.source = data.source
            match.sport = data.sport

            match.competition_id = (
                competition.id if competition else None
            )

            match.season_id = (
                season.id if season else None
            )

            match.home_team_id = home_team.id
            match.away_team_id = away_team.id

            match.home_team_name = home_team.name
            match.away_team_name = away_team.name

            match.match_date = match_date
            match.status = data.status

            match.home_score = data.home_score
            match.away_score = data.away_score

            return match

        match = Match(
            external_id=data.external_id,
            source=data.source,
            sport=data.sport,

            competition_id=(
                competition.id if competition else None
            ),

            season_id=(
                season.id if season else None
            ),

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
        self.session.flush()

        return match

    @staticmethod
    def parse_match_date(value):
        if isinstance(value, datetime):
            return value

        return datetime.fromisoformat(value)
from models.season import Season
from repositories.base_repository import BaseRepository


class SeasonRepository(BaseRepository):

    def get_by_name_and_competition(
        self,
        name: str,
        competition_id: int,
    ):
        return (
            self.session.query(Season)
            .filter(Season.name == name)
            .filter(Season.competition_id == competition_id)
            .first()
        )

    def get_or_create(
        self,
        name: str | None,
        competition_id: int | None,
    ):
        if not name or competition_id is None:
            return None

        season = self.get_by_name_and_competition(
            name=name,
            competition_id=competition_id,
        )

        if season:
            return season

        season = Season(
            name=name,
            competition_id=competition_id,
        )

        self.add(season)
        self.session.flush()

        return season